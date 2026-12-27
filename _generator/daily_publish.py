# -*- coding: utf-8 -*-
"""Daily publisher for GitHub Actions.

Each run selects 10 fresh titles from the title pools, builds full Chinese
articles with article_engine, appends them to news_bulk/{sub}_extra.jsonl,
rebuilds that single site (sitemap / RSS / AI index / pagination updated),
and prints the new URLs for search-engine submission.
"""
import os, sys, json, random, re, datetime
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE / 'data'))
sys.path.insert(0, str(HERE / 'titles'))

SUB = (os.environ.get('SITE_SUB') or 'bianpin').strip()
TZ8 = datetime.timezone(datetime.timedelta(hours=8))
TODAY = os.environ.get('BUILD_DATE') or datetime.datetime.now(TZ8).date().isoformat()
os.environ['BUILD_DATE'] = TODAY
os.environ['SITE_ONLY'] = SUB

import bulk_news
import article_engine as AE
import pools, templates, gen_news_titles as GT

SITE_CFG = {'bianpin': (pools.BIANPIN, templates.BIANPIN_EXTRA),
            'zhongpin': (pools.ZHONGPIN, templates.ZHONGPIN_EXTRA),
            'andian': (pools.ANDIAN, templates.ANDIAN_EXTRA)}[SUB]
cfg, extra_tpls = SITE_CFG
DOMAIN = {'bianpin': 'bianpin.nhpwr.com', 'zhongpin': 'zhongpin.nhpwr.com', 'andian': 'andian.nhpwr.com'}[SUB]

existing = bulk_news.load_bulk(SUB)
extra_path = HERE / 'news_bulk' / ('%s_extra.jsonl' % SUB)
already_today = False
if extra_path.exists():
    for line in extra_path.read_text(encoding='utf-8').splitlines():
        try:
            if json.loads(line).get('date') == TODAY:
                already_today = True
                break
        except Exception:
            pass

new_arts = []
if not already_today:
    used_titles = {GT.norm_text(x['title']) for x in existing}
    maxnum = 0
    for x in existing:
        m = re.search(r'(\d+)$', str(x.get('id', '')))
        if m:
            maxnum = max(maxnum, int(m.group(1)))
    usable = []
    import string
    for tpl in templates.COMMON + extra_tpls:
        fields = [f for _, f, _, _ in string.Formatter().parse(tpl['text']) if f]
        if all(GT.pool_of(cfg, f) for f in fields):
            usable.append((tpl, fields))
    rng = random.Random('daily|%s|%s' % (SUB, TODAY))
    kws_sorted = sorted(cfg['core_keywords'], key=len, reverse=True)
    rows, chosen_grams, chosen_nt = [], [], set()
    attempts = 0
    while len(rows) < 10 and attempts < 60000:
        attempts += 1
        tpl, fields = rng.choice(usable)
        m = GT.choose_slots(cfg, fields, rng)
        if 'prod' in fields and 'prod2' in fields and cfg.get('prod_pairs'):
            m['prod'], m['prod2'] = rng.choice(cfg['prod_pairs'])
        if 'alt' in fields and 'kw' in fields and (m.get('alt') == m.get('kw') or m.get('alt', '') in m.get('kw', '') or m.get('kw', '') in m.get('alt', '')):
            continue
        if 'prod' in fields and 'kw' in fields and GT.phrase_sim(m.get('prod', ''), m.get('kw', '')) > 0.5:
            continue
        if 'prod2' in fields and 'prod' in fields and (m.get('prod') == m.get('prod2') or m.get('prod', '') in m.get('prod2', '') or m.get('prod2', '') in m.get('prod', '')):
            continue
        try:
            title = GT.pretty_spacing(tpl['text'].format(**m))
        except Exception:
            continue
        if not GT.valid_title(title, cfg['core_keywords']):
            continue
        nt = GT.norm_text(title)
        if nt in used_titles or nt in chosen_nt:
            continue
        g = GT.grams(nt)
        if len(g) < 4:
            continue
        if any(len(g & cg) / float(len(g | cg)) > 0.55 for cg in chosen_grams):
            continue
        kw = next((k for k in kws_sorted if k in title), cfg['primary'])
        rows.append(dict(title=title, cat=tpl['cat'], tpl=tpl['text'], lt=GT.expand_lt(tpl.get('lt', '{kw}'), m), kw=kw, slots=dict(m)))
        chosen_grams.append(g)
        chosen_nt.add(nt)
    if len(rows) < 10:
        raise SystemExit('Could not generate 10 fresh titles (got %d)' % len(rows))
    AE.DATE = TODAY
    for i, r in enumerate(rows):
        art = AE.build_article(SUB, maxnum + i, r)
        art['date'] = TODAY
        new_arts.append(art)
    extra_path.parent.mkdir(parents=True, exist_ok=True)
    with extra_path.open('a', encoding='utf-8') as fh:
        for a in new_arts:
            fh.write(json.dumps(a, ensure_ascii=False, separators=(',', ':')) + '\n')
    print('generated %d articles for %s on %s: %s' % (len(new_arts), SUB, TODAY, ', '.join(a['id'] for a in new_arts)))
else:
    print('already published for %s on %s — rebuild only' % (SUB, TODAY))

# Reload fresh bulk (including newly appended lines) then rebuild this site
bulk_news._cache.pop(SUB, None)
import build_main
build_main.run()

# Output URLs for IndexNow / Bing submission
base = 'https://%s' % DOMAIN
urls = []
seen = set()
for a in new_arts:
    u = '%s/news/%s' % (base, a['id'])
    urls.append(u); seen.add(u)
if new_arts:
    hub = base + '/news/'
    if hub not in seen: urls.append(hub)
    for cat in sorted({a['cat'] for a in new_arts}):
        slug = bulk_news.CAT_SLUG.get(cat)
        if slug:
            u = '%s/news/cat-%s' % (base, slug)
            if u not in seen: urls.append(u); seen.add(u)
out_file = os.environ.get('NEW_URLS_FILE') or str(HERE.parent / 'new_urls.txt')
Path(out_file).write_text('\n'.join(urls) + '\n', encoding='utf-8')
print('NEW_URLS_FILE=%s count=%d' % (out_file, len(urls)))
for u in urls[:12]:
    print('  ' + u)
