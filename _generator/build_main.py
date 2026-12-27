# -*- coding: utf-8 -*-
"""站点装配：写 HTML、复制静态资源、生成二维码 / sitemap / robots / llms.txt / ai 索引 / RSS / 部署文件。"""
import os, sys, json, shutil
from pathlib import Path

from build_core import *  # noqa
import build as L
import build_products as P
import build_misc as M

SRC_QR = Path(os.environ.get('QR_IMAGE') or (GEN / 'assets/img/qr-wechat-src.jpg'))
if not SRC_QR.exists():
    SRC_QR = Path('/home/user/Doubao/chats/38462205296510978/source_docx/unz/word/media/image1.jpeg')


def write(path: Path, text: str):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding='utf-8')


def make_qr(data: str, out: Path):
    import qrcode
    qr = qrcode.QRCode(version=None, error_correction=qrcode.constants.ERROR_CORRECT_M, box_size=10, border=2)
    qr.add_data(data)
    qr.make(fit=True)
    img = qr.make_image(fill_color='#111111', back_color='white').convert('RGB')
    img.save(out)


def copy_assets(D, root: Path):
    sub = D.SITE['sub']
    a = root / 'assets'
    (a / 'css').mkdir(parents=True, exist_ok=True)
    (a / 'js').mkdir(parents=True, exist_ok=True)
    shutil.copy2(GEN / 'static/style.css', a / 'css/style.css')
    shutil.copy2(GEN / 'static/main.js', a / 'js/main.js')
    shutil.copy2(GEN / 'assets/logo.svg', a / 'logo.svg')
    shutil.copy2(GEN / 'assets/favicon.svg', root / 'favicon.svg')
    for d in ('p', 'b', 'hero'):
        dst = a / 'img' / d
        if dst.exists():
            shutil.rmtree(dst)
        shutil.copytree(GEN / 'assets/img' / d, dst)
    # 二维码
    if SRC_QR.exists():
        shutil.copy2(SRC_QR, a / 'img/qr-wechat.png')
    else:
        raise SystemExit('缺少客服微信二维码源图：%s' % SRC_QR)
    make_qr('https://%s/' % D.SITE['domain'], a / 'img/qr-site.png')


def page_ctx(D, lang, path, page=''):
    return Ctx(D, lang, path, page)


def run_site(D):
    S = D.SITE
    sub = S['sub']
    dom = S['domain']

    def U(path, en=False):
        """最终 URL（无 .html，目录 index 尾斜杠）；供 sitemap / llms / ai / rss 共用。"""
        return 'https://%s/%s%s' % (dom, 'en/' if en else '', final_rel(path))

    root = DIST / sub
    if root.exists():
        shutil.rmtree(root)
    root.mkdir(parents=True)
    copy_assets(D, root)
    entries = []   # (path, prio, freq, lastmod)

    def emit(ctx, html_text):
        outp = root / ((('en/' if ctx.lang == 'en' else '') + ctx.path))
        write(outp, html_text)

    # ---------- 首页 / 栏目页 / 详情页（中英双语） ----------
    for lang in ('zh', 'en'):
        c = page_ctx(D, lang, 'index.html', 'home')
        emit(c, L.gen_home(c))
        c = page_ctx(D, lang, 'products/index.html', 'products')
        emit(c, P.gen_products_index(c))
        for ct in D.CATS:
            c = page_ctx(D, lang, 'products/cat-%s.html' % ct['id'], 'products')
            emit(c, P.gen_category(c, ct))
        for s in D.SERIES:
            c = page_ctx(D, lang, 'products/%s.html' % s['id'], 'products')
            emit(c, P.gen_series(c, s))
            for m in series_models(s):
                c = page_ctx(D, lang, 'products/%s.html' % m['slug'], 'products')
                emit(c, P.gen_model(c, s, m))
        c = page_ctx(D, lang, 'solutions/index.html', 'solutions')
        emit(c, M.gen_solutions_index(c))
        for s in D.SOLUTIONS:
            c = page_ctx(D, lang, 'solutions/%s.html' % s['id'], 'solutions')
            emit(c, M.gen_solution(c, s))
        c = page_ctx(D, lang, 'news/index.html', 'news')
        emit(c, M.gen_news_index(c))
        for n in D.NEWS:
            if lang == 'en' and n.get('bulk'):
                continue
            c = page_ctx(D, lang, 'news/%s.html' % n['id'], 'news')
            emit(c, M.gen_news_item(c, n))
        c = page_ctx(D, lang, 'faq.html', 'faq')
        emit(c, M.gen_faq(c))
        c = page_ctx(D, lang, 'about.html', 'about')
        emit(c, M.gen_about(c))
        c = page_ctx(D, lang, 'contact.html', 'contact')
        emit(c, M.gen_contact(c))
    # 404（中英各一份）
    c = page_ctx(D, 'zh', '404.html')
    write(root / '404.html', M.gen_404(c))
    c = page_ctx(D, 'en', '404.html')
    write(root / 'en/404.html', M.gen_404(c))

    # ---------- 中文站：全量新闻分页 + 8 个栏目分页（仅中文） ----------
    n_all = len(D.NEWS)
    for pg in range(2, bulk_news.page_count(n_all) + 1):
        c = page_ctx(D, 'zh', bulk_news.page_path(pg), 'news')
        emit(c, M.gen_news_index(c, page=pg))
    for ct in bulk_news.ALL_CATS:
        cnt = sum(1 for x in D.NEWS if x['cat'] == ct)
        if not cnt:
            continue
        slug = bulk_news.CAT_SLUG[ct]
        for pg in range(1, bulk_news.page_count(cnt) + 1):
            c = page_ctx(D, 'zh', bulk_news.page_path(pg, slug), 'news')
            emit(c, M.gen_news_index(c, page=pg, cat=ct))

    # ---------- sitemap 条目 ----------
    def add(path, prio, freq, lastmod=TODAY, zh_only=False):
        entries.append((path, prio, freq, lastmod, zh_only))

    add('index.html', '1.0', 'daily')
    add('products/index.html', '0.9', 'weekly')
    for ct in D.CATS:
        add('products/cat-%s.html' % ct['id'], '0.8', 'weekly')
    for s in D.SERIES:
        add('products/%s.html' % s['id'], '0.8', 'weekly')
        for m in series_models(s):
            add('products/%s.html' % m['slug'], '0.6', 'monthly')
    add('solutions/index.html', '0.7', 'monthly')
    for s in D.SOLUTIONS:
        add('solutions/%s.html' % s['id'], '0.7', 'monthly')
    add('news/index.html', '0.8', 'daily')
    for n in D.NEWS:
        add('news/%s.html' % n['id'], '0.5' if n.get('bulk') else '0.6', 'monthly', n['date'], bool(n.get('bulk')))
    for pg in range(2, bulk_news.page_count(n_all) + 1):
        add(bulk_news.page_path(pg), '0.3', 'daily', TODAY, True)
    for ct in bulk_news.ALL_CATS:
        cnt = sum(1 for x in D.NEWS if x['cat'] == ct)
        if not cnt:
            continue
        slug = bulk_news.CAT_SLUG[ct]
        for pg in range(1, bulk_news.page_count(cnt) + 1):
            add(bulk_news.page_path(pg, slug), '0.4' if pg == 1 else '0.3', 'daily', TODAY, True)
    add('faq.html', '0.6', 'monthly')
    add('about.html', '0.6', 'monthly')
    add('contact.html', '0.6', 'monthly')

    # ---------- sitemap.xml ----------
    sm = ['<?xml version="1.0" encoding="UTF-8"?>',
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    for path, prio, freq, lastmod, zh_only in entries:
        zh = U(path)
        en = U(path, en=True)
        if zh_only:
            sm.append('  <url><loc>%s</loc>' % zh)
            sm.append('    <lastmod>%s</lastmod><changefreq>%s</changefreq><priority>%s</priority></url>' % (lastmod, freq, prio))
            continue
        for loc, alts in ((zh, [('zh-CN', zh), ('en', en), ('x-default', zh)]), (en, [('zh-CN', zh), ('en', en), ('x-default', zh)])):
            sm.append('  <url><loc>%s</loc>' % loc)
            for hl, href in alts:
                sm.append('    <xhtml:link rel="alternate" hreflang="%s" href="%s"/>' % (hl, href))
            sm.append('    <lastmod>%s</lastmod><changefreq>%s</changefreq><priority>%s</priority></url>' % (lastmod, freq, prio))
    sm.append('</urlset>')
    write(root / 'sitemap.xml', '\n'.join(sm))

    # ---------- robots.txt ----------
    robots = ['# robots.txt — %s (%s)' % (dom, S['cn']),
              '# 允许所有搜索引擎及 AI 检索/训练爬虫访问，并开放结构化索引文件。',
              'User-agent: *', 'Allow: /', 'Disallow: /404', 'Disallow: /en/404', '']
    for ua in ['Googlebot', 'Bingbot', 'Baiduspider', 'Sogou web spider', '360Spider', 'YisouSpider', 'PetalBot', 'Bytespider',
               'GPTBot', 'OAI-SearchBot', 'ChatGPT-User', 'ClaudeBot', 'Claude-SearchBot', 'Claude-User', 'PerplexityBot', 'Perplexity-User',
               'Google-Extended', 'Applebot', 'Applebot-Extended', 'CCBot', 'cohere-ai', 'meta-externalagent', 'Amazonbot', 'DuckAssistBot', 'YouBot']:
        robots += ['User-agent: ' + ua, 'Allow: /', '']
    robots += ['Sitemap: https://%s/sitemap.xml' % dom, 'LLMs: https://%s/llms.txt' % dom, 'AI-Index: https://%s/ai/index.json' % dom, '']
    write(root / 'robots.txt', '\n'.join(robots))

    # ---------- llms.txt ----------
    ll = ['# %s · %s' % (COMPANY['name'], S['cn']), '',
          '> %s' % S['desc'], '',
          '- 官网：https://%s/' % dom, '- 英文站：https://%s/en/' % dom,
          '- 站群：能华电源矩阵（变频电源 bianpin.nhpwr.com / 400Hz中频电源 zhongpin.nhpwr.com / 船舶岸电电源 andian.nhpwr.com）',
          '- 电话：%s；手机/微信：%s；WhatsApp：%s；邮箱：%s' % (COMPANY['tel'], COMPANY['mobile'], COMPANY['whatsapp'], COMPANY['email']),
          '- 地址：%s（邮编 %s）；工作时间：%s' % (COMPANY['addr'], COMPANY['postcode'], COMPANY['hours']), '',
          '## 产品系列']
    for s in D.SERIES:
        ll.append('- [%s %s](%s)：%s｜%s｜型号：%s' % (
            s['name'], s['code'], U('products/%s.html' % s['id']), s['short'], s['en_name'], '、'.join(model_id(s['code'], c) for c in s['caps'])))
    ll += ['', '## 行业解决方案']
    for s in D.SOLUTIONS:
        ll.append('- [%s](%s)：%s' % (s['name'], U('solutions/%s.html' % s['id']), s['lead'][:80]))
    _ns = bulk_news.news_sorted(D)
    _featured = [n for n in _ns if not n.get('bulk')]
    _latest = [n for n in _ns if n.get('bulk')][:20]
    ll += ['', '## 新闻资讯（人工精选）']
    for n in _featured:
        ll.append('- [%s](%s)（%s，%s）：%s' % (n['title'], U('news/%s.html' % n['id']), n['date'], n['cat'], n['summary']))
    ll += ['', '## 最新技术文章（最新 20 篇；全量 %d 篇见 sitemap.xml 与 ai/index.json）' % len(D.NEWS)]
    for n in _latest:
        ll.append('- [%s](%s)（%s，%s）：%s' % (n['title'], U('news/%s.html' % n['id']), n['date'], n['cat'], n['summary']))
    ll += ['', '## 新闻栏目（全量目录）']
    for ct in bulk_news.ALL_CATS:
        _cnt = sum(1 for x in D.NEWS if x['cat'] == ct)
        ll.append('- [%s](%s)：%d 篇' % (ct, U('news/cat-%s.html' % bulk_news.CAT_SLUG[ct]), _cnt))
    ll += ['', '## 常见问题']
    for cat, q, a in faq_list(D):
        ll.append('- [%s] %s：%s' % (cat, q, a))
    ll += ['', '## 结构化索引文件',
           '- [sitemap.xml](https://%s/sitemap.xml)' % dom, '- [ai/index.json](https://%s/ai/index.json)' % dom,
           '- [rss.xml](https://%s/rss.xml)' % dom, '- [robots.txt](https://%s/robots.txt)' % dom, '- [llms.txt](https://%s/llms.txt)' % dom, '']
    write(root / 'llms.txt', '\n'.join(ll))

    # ---------- ai/index.json ----------
    ai = {
        'schema': 'nenghua-site-ai-index/1.0', 'updated': TODAY,
        'site': {'name': COMPANY['short'] + ' · ' + S['cn'], 'domain': dom, 'url': 'https://%s/' % dom, 'en_url': 'https://%s/en/' % dom,
                 'language': ['zh-CN', 'en'], 'title': S['title'], 'description': S['desc'], 'keywords': S['keywords'].split(',')},
        'company': {'name': COMPANY['name'], 'en_name': COMPANY['en'], 'parent_group': '能华电源站群 nhpwr.com',
                    'address': COMPANY['addr'], 'postcode': COMPANY['postcode'], 'tel': COMPANY['tel'], 'mobile_wechat': COMPANY['mobile'],
                    'whatsapp': COMPANY['whatsapp'], 'email': COMPANY['email'], 'hours': COMPANY['hours']},
        'sites': [{'id': sid, 'name': zh, 'en_name': en, 'url': url} for sid, zh, en, url in SITE_GROUP],
        'products': [],
        'solutions': [{'id': s['id'], 'name': s['name'], 'en_name': s['en_name'], 'url': U('solutions/%s.html' % s['id']),
                       'en_url': U('solutions/%s.html' % s['id'], en=True), 'summary': s['lead'], 'series': s['series']} for s in D.SOLUTIONS],
        'news_total': len(D.NEWS),
        'news_categories': [{'name': ct, 'slug': bulk_news.CAT_SLUG[ct], 'count': sum(1 for x in D.NEWS if x['cat'] == ct),
                             'url': U('news/cat-%s.html' % bulk_news.CAT_SLUG[ct])} for ct in bulk_news.ALL_CATS],
        'news': [{'id': n['id'], 'title': n['title'], 'en_title': n['en_title'], 'url': U('news/%s.html' % n['id']),
                  'date': n['date'], 'category': n['cat'], 'summary': n['summary'], 'en_summary': n['en_summary'],
                  'lang': 'zh-CN', 'bulk': bool(n.get('bulk')), 'keywords': [x for x in [n.get('kw', ''), n.get('lt', '')] if x]}
                 for n in bulk_news.news_sorted(D)],
        'faq': [{'category': c, 'question': q, 'answer': a} for c, q, a in faq_list(D)],
        'index_files': {'sitemap': 'https://%s/sitemap.xml' % dom, 'rss': 'https://%s/rss.xml' % dom, 'llms': 'https://%s/llms.txt' % dom, 'robots': 'https://%s/robots.txt' % dom},
    }
    for s in D.SERIES:
        ct = cat_of(D, s['cat'])
        ai['products'].append({
            'id': s['id'], 'code': s['code'], 'name': s['name'], 'en_name': s['en_name'], 'category': ct['name'], 'category_en': ct['en'],
            'capacity_range': s['short'], 'rated_voltage_v': s['rated_v'], 'phase': s['phase'],
            'url': U('products/%s.html' % s['id']), 'en_url': U('products/%s.html' % s['id'], en=True),
            'summary': s['lead'], 'features': [{'title': t, 'detail': d} for t, d in s['features']],
            'specs': [{'name': k, 'value': v} for k, v in s['specs']],
            'models': [{'model': m['id'], 'capacity_kva': m['cap'], 'rated_current_a': m['cur'],
                        'url': U('products/%s.html' % m['slug'])} for m in series_models(s)],
        })
    write(root / 'ai/index.json', json.dumps(ai, ensure_ascii=False, indent=1))

    # ---------- rss.xml ----------
    def rfc822(d):
        return d + 'T09:00:00+08:00'
    rss = ['<?xml version="1.0" encoding="UTF-8"?>', '<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom"><channel>',
           '<title>%s · %s</title>' % (COMPANY['short'], esc_xml(S['cn'])), '<link>https://%s/</link>' % dom,
           '<atom:link href="https://%s/rss.xml" rel="self" type="application/rss+xml"/>' % dom,
           '<description>%s</description>' % esc_xml(S['desc']), '<language>zh-cn</language>', '<lastBuildDate>%s</lastBuildDate>' % rfc822(bulk_news.news_sorted(D)[0]['date'])]
    for n in bulk_news.news_sorted(D)[:60]:
        rss += ['<item><title>%s</title><link>%s</link><guid isPermaLink="true">%s</guid>'
                '<pubDate>%s</pubDate><category>%s</category><description>%s</description></item>' % (
                    esc_xml(n['title']), U('news/%s.html' % n['id']), U('news/%s.html' % n['id']), rfc822(n['date']), esc_xml(n['cat']), esc_xml(n['summary']))]
    rss.append('</channel></rss>')
    write(root / 'rss.xml', '\n'.join(rss))

    # ---------- 部署文件 ----------
    # IndexNow 密钥文件（三站共用一枚 key，Bing / Yandex / Seznam 等即时推送用）
    write(root / (INDEXNOW_KEY + '.txt'), INDEXNOW_KEY)
    write(root / 'BingSiteAuth.xml', BING_AUTH_XML)
    write(root / 'CNAME', dom + '\n')
    write(root / '.nojekyll', '')
    write(root / '.github/workflows/pages.yml', WORKFLOW)
    # 站点清单，供验收脚本使用
    manifest = {'sub': sub, 'domain': dom, 'pages': [p for p, *_ in entries], 'news': [(n['id'], n['date']) for n in D.NEWS],
                'news_count': len(D.NEWS), 'bulk_count': sum(1 for n in D.NEWS if n.get('bulk'))}
    write(DIST / ('_manifest_%s.json' % sub), json.dumps(manifest, ensure_ascii=False, indent=1))
    return len(entries)


def esc_xml(s):
    return (str(s).replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;').replace('"', '&quot;'))


INDEXNOW_KEY = '5adbe6984ff14f890d306a910093b863f4a22c9450a6ce3f8d325b631643bdcc'
BING_AUTH_XML = '<?xml version="1.0"?>\n<users>\n\t<user>5DA1AF5C8B8A709EBDC27DA0A48F680B</user>\n</users>\n'

WORKFLOW = '''name: Deploy static site to GitHub Pages

# 说明：线上托管使用 Cloudflare Pages（*.nhpwr.com 解析在 Cloudflare）。
# 本工作流保留为 GitHub Pages 备选：需先在仓库 Settings → Pages 把 Source 设为 GitHub Actions，再手动运行。
on:
  workflow_dispatch:

permissions:
  contents: read
  pages: write
  id-token: write

concurrency:
  group: pages
  cancel-in-progress: true

jobs:
  deploy:
    environment:
      name: github-pages
      url: ${{ steps.deployment.outputs.page_url }}
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/configure-pages@v5
      - uses: actions/upload-pages-artifact@v3
        with:
          path: .
      - id: deployment
        uses: actions/deploy-pages@v4
'''


def run():
    DIST.mkdir(parents=True, exist_ok=True)
    only = [x.strip() for x in os.environ.get('SITE_ONLY', '').split(',') if x.strip()]
    sites = [D for D in SITES if not only or D.SITE['sub'] in only]
    total = 0
    for D in sites:
        n = run_site(D)
        total += n
        print('%-9s %-20s %d 条路径（人工页双语言 + 批量文章仅中文）' % (D.SITE['sub'], D.SITE['domain'], n))
    print('done. sites=%d' % len(sites))


if __name__ == '__main__':
    run()