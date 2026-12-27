# -*- coding: utf-8 -*-
"""解决方案 / 新闻 / FAQ / 关于 / 联系 / 404。"""
import re
from build_core import *  # noqa
from build import (banner_html, crumb_html, cta_html, breadcrumb_jsonld, series_card, rel_cards, series_pool,
                   page_html, icon, ui, e, is_en, fmt_cap, org_jsonld)


def _banner(c, name, title, sub='', as_h1=True):
    return banner_html(c, banner_name(c.D, name), title, sub, as_h1=as_h1)


# --------------------------------------------------------------------------------------
# Solutions
# --------------------------------------------------------------------------------------
def gen_solutions_index(c):
    D = c.D
    en = is_en(c)
    S = D.SITE
    title = ('%s行业解决方案_按行业选配电源 - 济南能华机电' % S['cn']) if not en else ('%s – Industry Solutions | NENGHUA POWER' % SUB_LABEL_EN[S['sub']])
    desc = ('能华机电%s行业解决方案：%s。' % (S['cn'], '、'.join(s['name'] for s in D.SOLUTIONS))) if not en else \
        ('NENGHUA POWER %s solutions: %s.' % (S['en_name'], '; '.join(s['en_name'] for s in D.SOLUTIONS)))
    kw = ('%s解决方案,%s应用' % (S['cn'], S['cn'])) if not en else (S['en_name'] + ' solutions, applications')
    cards = []
    for s in D.SOLUTIONS:
        first = D.SERIES_BY_ID[s['series'][0]]
        cards.append('<article class="sol-card"><a class="im" href="%s"><img src="%s" alt="%s" loading="lazy" width="900" height="675"></a>'
                     '<div class="tx"><h3><a href="%s">%s</a></h3><p>%s</p><a class="more-link" href="%s">%s %s</a></div></article>' % (
                         e(c.href('/solutions/%s.html' % s['id'])), e(c.img('p/p%d.webp' % first['cover'])), e(s['en_name'] if en else s['name']),
                         e(c.href('/solutions/%s.html' % s['id'])), e(s['en_name'] if en else s['name']),
                         e(s['en_lead'] if en else s['lead']), e(c.href('/solutions/%s.html' % s['id'])),
                         '查看方案' if not en else 'View solution', ui('right')))
    body = _banner(c, 'solutions', '解决方案' if not en else 'Solutions', S['en_name'])
    body += crumb_html(c, [('解决方案' if not en else 'Solutions', None)])
    body += '<section class="sec"><div class="wrap"><div class="sol-grid">%s</div></div></section>' % ''.join(cards)
    body += cta_html(c) + '<div style="height:50px"></div>'
    ld = [breadcrumb_jsonld(c, [('解决方案' if not en else 'Solutions', '/solutions/index.html')]),
          {'@context': 'https://schema.org', '@type': 'CollectionPage', 'name': title, 'description': desc, 'url': c.abs()}]
    return page_html(c, title, desc, kw, body, jsonld=ld, og_image='b/solutions.jpg')


def gen_solution(c, s):
    D = c.D
    en = is_en(c)
    S = D.SITE
    c.path = 'solutions/%s.html' % s['id']
    c.depth = 1 + (1 if en else 0)
    name = s['en_name'] if en else s['name']
    lead = s['en_lead'] if en else s['lead']
    title = ('%s_%s解决方案 - 济南能华机电' % (s['name'], S['cn'])) if not en else ('%s – %s Solution | NENGHUA POWER' % (s['en_name'], SUB_LABEL_EN[S['sub']]))
    desc = s['lead'][:120] if not en else s['en_lead'][:155]
    kw = '%s,%s方案,%s' % (s['name'], s['name'], S['cn']) if not en else '%s, %s solution' % (s['en_name'], S['en_name'])
    body = _banner(c, s['banner'], name, S['en_name'])
    body += crumb_html(c, [('解决方案' if not en else 'Solutions', '/solutions/index.html'), (name, None)])
    body += ('<section style="padding-top:48px"><div class="wrap"><div class="art" style="max-width:920px;margin:0 auto">'
             '<p style="font-size:17px;color:#2f3743;line-height:2;background:#f4f8ff;border-left:3px solid #1a6fd4;padding:16px 20px;border-radius:0 6px 6px 0">%s</p>') % e(lead)
    body_paras = (s.get('en_body') or s['body']) if en else s['body']
    body += '<div class="prose" style="margin-top:22px">%s</div>' % ''.join('<p>%s</p>' % e(p) for p in body_paras)
    point_items = (s.get('en_points') or s['points']) if en else s['points']
    pts = ''.join('<div><b>%s</b><p>%s</p></div>' % (e(t), e(d)) for t, d in point_items)
    body += '<div class="sol-points">%s</div></div></section>' % pts
    rec = [D.SERIES_BY_ID[x] for x in s['series'] if x in D.SERIES_BY_ID]
    body += '<div class="wrap"><section class="rel"><h2>%s</h2><div class="pg">%s</div></section></div>' % (
        '推荐机型' if not en else 'Recommended series', ''.join(series_card(c, x, en) for x in rec))
    others = ''.join('<li><a href="%s">%s %s</a></li>' % (e(c.href('/solutions/%s.html' % o['id'])), ui('right'), e(o['en_name'] if en else o['name'])) for o in D.SOLUTIONS if o['id'] != s['id'])
    body += ('<div class="wrap" style="margin-top:34px"><div class="prose"><h3>%s</h3><ul>%s</ul></div></div>') % (
        '其他解决方案' if not en else 'Other solutions', others)
    body += cta_html(c) + '<div style="height:50px"></div>'
    ld = [breadcrumb_jsonld(c, [('解决方案' if not en else 'Solutions', '/solutions/index.html'), (name, '/solutions/%s.html' % s['id'])]),
          {'@context': 'https://schema.org', '@type': 'Service', 'name': name, 'description': lead, 'url': c.abs(),
           'serviceType': 'Power supply solution', 'provider': {'@type': 'Organization', 'name': COMPANY['name'] if not en else COMPANY['en'], 'url': 'https://%s/' % S['domain']}}]
    return page_html(c, title, desc, kw, body, jsonld=ld, og_image='b/%s.jpg' % banner_name(D, s['banner']))


# --------------------------------------------------------------------------------------
# News
# --------------------------------------------------------------------------------------
def _date_parts(d):
    y, m, dd = d.split('-')
    return m + '-' + dd, y


def _news_card(c, n, en=False):
    D = c.D
    md, yr = _date_parts(n['date'])
    return ('<article class="nitem"><div class="d"><b>%s</b><span>%s</span></div>'
            '<div><h3><a href="%s">%s</a></h3><div class="meta"><em>%s</em><time datetime="%s">%s</time></div><p>%s</p>'
            '<a class="more-link" href="%s">%s</a></div></article>') % (
        e(md), e(yr), e(c.href('/news/%s.html' % n['id'])), e(n['en_title'] if en else n['title']),
        e(NEWS_CAT_EN.get(n['cat'], n['cat']) if en else n['cat']), e(n['date']), e(n['date']),
        e(n['en_summary'] if en else n['summary']), e(c.href('/news/%s.html' % n['id'])), '查看详情' if not en else 'Read more')


def _pager_html(c, page, pages, cat_slug=None):
    if pages <= 1:
        return ''
    def url(p):
        return c.href('/' + bulk_news.page_path(p, cat_slug))
    nums = sorted(set([1, pages] + list(range(max(1, page - 2), min(pages, page + 2) + 1))))
    parts = []
    if page > 1:
        parts.append('<a href="%s" rel="prev">上一页</a>' % e(url(page - 1)))
    else:
        parts.append('<span class="dis">上一页</span>')
    last = 0
    for x in nums:
        if x - last > 1:
            parts.append('<span class="gap">…</span>')
        if x == page:
            parts.append('<span class="cur">%d</span>' % x)
        else:
            parts.append('<a href="%s">%d</a>' % (e(url(x)), x))
        last = x
    if page < pages:
        parts.append('<a href="%s" rel="next">下一页</a>' % e(url(page + 1)))
    else:
        parts.append('<span class="dis">下一页</span>')
    return '<div class="pager">%s</div><div class="pager-info">第 %d / %d 页</div>' % (''.join(parts), page, pages)


def gen_news_index(c, page=1, cat=None):
    """新闻列表：中文站分页 + 8 个栏目分页；英文站只列人工精选文章。"""
    D = c.D
    en = is_en(c)
    S = D.SITE
    sub = S['sub']
    if en:
        all_items = [n for n in bulk_news.news_sorted(D) if not n.get('bulk')]
        cats = []
        for ct in bulk_news.ALL_CATS:
            if any(n['cat'] == ct for n in all_items):
                cats.append(ct)
        items, pages, page = all_items, 1, 1
        cat_slug = None
        title = 'News & Technical Articles – %s | NENGHUA POWER' % SUB_LABEL_EN[sub]
        desc = 'News, technical articles and company updates from NENGHUA POWER about %s.' % S['en_name']
        kw = S['en_name'] + ' news, articles'
    else:
        all_items = bulk_news.news_sorted(D)
        if cat and cat in bulk_news.ALL_CATS:
            items = [n for n in all_items if n['cat'] == cat]
        else:
            cat = None
            items = all_items
        pages = bulk_news.page_count(len(items))
        page = max(1, min(int(page or 1), pages))
        cat_slug = bulk_news.CAT_SLUG.get(cat) if cat else None
        size = bulk_news.PAGE_SIZE
        items = items[(page - 1) * size: page * size]
        base = '%s新闻中心' % S['cn']
        ptitle = base if not cat else ('%s新闻中心_%s' % (S['cn'], cat))
        if page > 1:
            ptitle += '_第%d页' % page
        title = ptitle + ' - 济南能华机电'
        if cat:
            desc = '能华机电%s新闻中心「%s」栏目：%s。' % (S['cn'], cat, bulk_news.CAT_DESC.get(cat, ''))
        else:
            desc = ('能华机电%s新闻中心：技术文章、选型指南、维护与故障、行业资讯、对比问答、应用案例、采购与报价与公司动态。' % S['cn'])
        if page > 1:
            desc += '第 %d 页。' % page
        kw = '%s新闻,%s资讯,%s技术文章' % (S['cn'], S['cn'], S['cn'])
        if cat:
            kw = '%s,%s%s,%s新闻' % (cat, S['cn'], cat, S['cn'])
    # 栏目导航
    pills = []
    if en:
        pills = ['<a class="pill on" href="%s">All</a>' % e(c.href('/news/index.html'))]
        for ct in cats:
            pills.append('<a class="pill" href="%s">%s</a>' % (e(c.href('/news/index.html')), e(NEWS_CAT_EN.get(ct, ct))))
    else:
        n_all = len(all_items)
        pills.append('<a class="pill%s" href="%s">全部</a>' % ('' if cat else ' on', e(c.href('/news/index.html'))))
        for ct in bulk_news.ALL_CATS:
            cnt = sum(1 for x in all_items if x['cat'] == ct)
            pills.append('<a class="pill%s" href="%s">%s</a>' % (' on' if cat == ct else '', e(c.href('/news/' + 'cat-%s.html' % bulk_news.CAT_SLUG[ct])), e(ct)))
    body = _banner(c, 'news', '新闻中心' if not en else 'News', S['en_name'])
    if not en and cat:
        body += crumb_html(c, [('新闻中心', '/news/index.html'), (cat, None)])
    elif not en and page > 1:
        body += crumb_html(c, [('新闻中心', '/news/index.html'), ('第%d页' % page, None)])
    else:
        body += crumb_html(c, [('新闻中心' if not en else 'News', None)])
    summary_line = ''
    if not en:
        summary_line = '<p class="nstat">共 <b>%d</b> 篇文章%s%s</p>' % (
            len([x for x in all_items if (cat is None or x['cat'] == cat)]),
            ' · 栏目：' + e(cat) if cat else '',
            ' · 每页 %d 篇' % bulk_news.PAGE_SIZE)
    body += ('<section class="sec" style="padding-top:44px"><div class="wrap"><div class="pills" data-filter-group>%s</div>%s'
             '<div class="nlist">%s</div>%s</div></section>') % (
        ''.join(pills), summary_line, ''.join(_news_card(c, n, en) for n in items),
        _pager_html(c, page, pages, cat_slug) if not en else '')
    body += cta_html(c) + '<div style="height:50px"></div>'
    ld = [breadcrumb_jsonld(c, [('新闻中心' if not en else 'News', '/news/index.html')] + ([(cat, '/news/' + 'cat-%s.html' % cat_slug)] if (cat and cat_slug) else [])),
          {'@context': 'https://schema.org', '@type': 'CollectionPage', 'name': title, 'description': desc, 'url': c.abs(), 'inLanguage': 'en' if en else 'zh-CN'}]
    return page_html(c, title, desc, kw, body, jsonld=ld, og_image='b/news.jpg', noen=(not en and (cat is not None or page > 1)))


def render_blocks(blocks, c=None):
    out = []
    for b in blocks:
        if isinstance(b, str):
            out.append('<p>%s</p>' % e(b))
        elif isinstance(b, (tuple, list)) and len(b) == 2:
            tag, val = b
            if tag == 'h2':
                out.append('<h2>%s</h2>' % e(val))
            elif tag == 'h3':
                out.append('<h3>%s</h3>' % e(val))
            elif tag in ('ul', 'ol'):
                out.append('<%s>%s</%s>' % (tag, ''.join('<li>%s</li>' % e(x) for x in val), tag))
            elif tag == 'p':
                out.append('<p>%s</p>' % e(val))
            elif tag == 'table':
                rows = val
                if not rows:
                    continue
                head = rows[0]
                rest = rows[1:]
                out.append('<div class="tbl-wrap"><table class="tbl"><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>' % (
                    ''.join('<th>%s</th>' % e(x) for x in head),
                    ''.join('<tr>%s</tr>' % ''.join('<td>%s</td>' % e(x) for x in r) for r in rest)))
            elif tag == 'faq':
                out.append('<div class="art-faq">%s</div>' % ''.join(
                    '<details class="faq"><summary>%s</summary><div class="ans">%s</div></details>' % (e(q), e(a)) for q, a in val))
            elif tag == 'concl':
                out.append('<div class="art-concl"><span>结论</span>%s</div>' % e(val))
            elif tag == 'links':
                lis = []
                for label, path in val:
                    href = c.href(path) if c is not None else path
                    lis.append('<li><a href="%s">%s</a></li>' % (e(href), e(label)))
                out.append('<div class="art-links"><h3>相关页面</h3><ul>%s</ul></div>' % ''.join(lis))
            else:
                out.append('<p>%s</p>' % e(val))
        else:
            out.append('<p>%s</p>' % e(str(b)))
    return ''.join(out)


def gen_news_item(c, n):
    D = c.D
    en = is_en(c)
    S = D.SITE
    bulk = bool(n.get('bulk'))
    c.path = 'news/%s.html' % n['id']
    c.depth = 1 + (1 if en else 0)
    cat_slug = bulk_news.CAT_SLUG.get(n['cat'])
    cat_url = ('/news/cat-%s.html' % cat_slug) if cat_slug else None
    title = (n['title'] + ' - ' + S['cn'] + ' - 济南能华机电') if not en else (n['en_title'] + ' | NENGHUA POWER')
    desc = n['summary'] if not en else n['en_summary']
    if not en and bulk:
        kw = ','.join([x for x in [n.get('kw', ''), n.get('lt', ''), n['cat'], S['cn']] if x])[:180]
    else:
        kw = (n['title'].replace('：', ',').replace('，', ',')[:60] + ',' + n['cat'] + ',' + S['cn']) if not en else n['en_title']
    body = _banner(c, 'news', '新闻中心' if not en else 'News', S['en_name'], as_h1=False)
    if not en:
        if bulk:
            body += crumb_html(c, [('新闻中心', '/news/index.html'), (n['cat'], cat_url), ('正文', None)])
            meta = ('<div class="art-meta"><span>发布日期：<time datetime="%s">%s</time></span><span>分类：<a href="%s">%s</a></span>'
                    '<span>作者：能华机电技术部</span><span>来源：能华机电</span></div>') % (
                e(n['date']), e(n['date']), e(c.href(cat_url)), e(n['cat']))
        else:
            body += crumb_html(c, [('新闻中心', '/news/index.html'), (n['cat'], None)])
            meta = ('<div class="art-meta"><span>发布日期：<time datetime="%s">%s</time></span><span>分类：<a href="%s">%s</a></span><span>来源：能华机电</span></div>') % (
                e(n['date']), e(n['date']), e(c.href('/news/index.html') + '?cat=' + urllib.parse.quote(n['cat'])), e(n['cat']))
        art = ('<article class="art"><h1>%s</h1>%s'
               '<div class="art-body"><p class="lead">%s</p>%s</div></article>') % (
            e(n['title']), meta, e(n['summary']), render_blocks(n['body'], c))
    else:
        art = ('<article class="art"><h1>%s</h1><div class="art-meta"><span>Published: <time datetime="%s">%s</time></span><span>Category: %s</span><span>Source: NENGHUA POWER</span></div>'
               '<div class="art-body"><p class="lead">%s</p>'
               '<p>The full application note for this topic is published in Chinese. <a href="%s" style="color:#1a6fd4;text-decoration:underline">Read the full Chinese article</a>, or <a href="%s" style="color:#1a6fd4;text-decoration:underline">contact our engineers</a> for an English technical note with selection data for your application.</p>'
               '</div></article>') % (
            e(n['en_title']), e(n['date']), e(n['date']), e(NEWS_CAT_EN.get(n['cat'], n['cat'])), e(n['en_summary']),
            e(c.href('/news/%s.html' % n['id'])), e(c.href('/contact.html')))
    body += '<section class="sec" style="padding-top:44px"><div class="wrap">' + art + '</div></section>'
    # prev / next：批量文章按同栏目相邻；人工文章按非批量文章相邻（避免英文页指向中文批量页）
    if bulk:
        same = [x for x in D.NEWS if x['cat'] == n['cat']]
        ids = [x['id'] for x in same]
        i = ids.index(n['id'])
        prev_n = same[i - 1] if i > 0 else None
        next_n = same[i + 1] if i < len(same) - 1 else None
    else:
        base = [x for x in bulk_news.news_sorted(D) if not x.get('bulk')]
        ids = [x['id'] for x in base]
        i = ids.index(n['id'])
        prev_n = base[i - 1] if i > 0 else None
        next_n = base[i + 1] if i < len(base) - 1 else None
    pn = '<div class="wrap"><div class="art"><div class="pn">%s%s</div></div></div>' % (
        ('<a href="%s">%s：%s</a>' % (e(c.href('/news/%s.html' % prev_n['id'])), '上一篇' if not en else 'Previous', e(prev_n['en_title'] if en else prev_n['title']))) if prev_n else '<span></span>',
        ('<a class="nx" href="%s">%s：%s</a>' % (e(c.href('/news/%s.html' % next_n['id'])), '下一篇' if not en else 'Next', e(next_n['en_title'] if en else next_n['title']))) if next_n else '')
    body += pn
    # 相关文章
    if bulk:
        same = [x for x in D.NEWS if x['cat'] == n['cat']]
        ids = [x['id'] for x in same]
        i = ids.index(n['id'])
        picks = []
        for d in (1, -1, 2, -2, 3, -3):
            j = i + d
            if 0 <= j < len(same) and same[j]['id'] != n['id'] and same[j] not in picks:
                picks.append(same[j])
            if len(picks) >= 3:
                break
        rel = picks
    else:
        rel = [x for x in bulk_news.news_sorted(D) if x['id'] != n['id'] and not x.get('bulk')][:3]
    rel_html = ''.join(_news_card(c, x, en) for x in rel)
    body += '<div class="wrap"><section class="rel"><h2>%s</h2><div class="nlist">%s</div></section></div>' % ('相关文章' if not en else 'Related articles', rel_html)
    body += cta_html(c) + '<div style="height:50px"></div>'
    zh_url = c.abs('/news/%s.html' % n['id'], en=False)
    en_url = c.abs('/news/%s.html' % n['id'], en=True)
    if en:
        crumb_ld = breadcrumb_jsonld(c, [('News', '/news/index.html'), (n['cat'], '/news/index.html')])
    elif bulk:
        crumb_ld = breadcrumb_jsonld(c, [('新闻中心', '/news/index.html'), (n['cat'], cat_url)])
    else:
        crumb_ld = breadcrumb_jsonld(c, [('新闻中心', '/news/index.html'), (n['cat'], '/news/index.html')])
    if bulk:
        # 统计正文中文字符数（不含标签）
        plain = []
        for b in n['body']:
            if not isinstance(b, (tuple, list)):
                plain.append(str(b)); continue
            tag, val = b
            if isinstance(val, str):
                plain.append(val)
            elif isinstance(val, list):
                if tag == 'table':
                    plain.extend(' '.join(map(str, r)) for r in val)
                elif tag == 'faq':
                    for q, a in val:
                        plain.extend([q, a])
                elif tag == 'links':
                    plain.extend(x[0] for x in val)
                else:
                    plain.extend(map(str, val))
        wc = len(re.sub(r'\s+', '', ''.join(plain)))
        ld = [crumb_ld,
              {'@context': 'https://schema.org', '@type': 'Article', 'headline': n['title'], 'description': desc,
               'datePublished': n['date'], 'dateModified': n['date'], 'inLanguage': 'zh-CN',
               'mainEntityOfPage': {'@type': 'WebPage', '@id': zh_url}, 'url': zh_url,
               'image': ['https://%s/assets/img/b/%s.jpg' % (S['domain'], banner_name(D, 'news'))],
               'author': {'@type': 'Organization', 'name': '济南能华机电设备有限公司技术部'},
               'publisher': {'@type': 'Organization', 'name': COMPANY['name'], 'logo': {'@type': 'ImageObject', 'url': 'https://%s/assets/logo.svg' % S['domain']}},
               'articleSection': n['cat'], 'keywords': kw, 'wordCount': wc,
               'isPartOf': {'@type': 'Blog', '@id': c.abs('/news/index.html'), 'name': S['cn'] + '新闻中心'}}]
        faqs = []
        for b in n['body']:
            if isinstance(b, (list, tuple)) and len(b) == 2 and b[0] == 'faq':
                faqs.extend(b[1])
        if faqs:
            ld.append({'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
                {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in faqs]})
        return page_html(c, title, desc, kw, body, jsonld=ld, page_type='article', og_image='b/%s.jpg' % banner_name(D, 'news'), noen=True)
    ld = [crumb_ld,
          {'@context': 'https://schema.org', '@type': 'NewsArticle', 'headline': n['en_title'] if en else n['title'],
           'description': desc, 'datePublished': n['date'], 'dateModified': n['date'], 'inLanguage': 'en' if en else 'zh-CN',
           'mainEntityOfPage': {'@type': 'WebPage', '@id': zh_url}, 'url': en_url if en else zh_url,
           'image': ['https://%s/assets/img/b/%s.jpg' % (S['domain'], banner_name(D, 'news'))],
           'author': {'@type': 'Organization', 'name': COMPANY['name'] if not en else COMPANY['en']},
           'publisher': {'@type': 'Organization', 'name': COMPANY['name'] if not en else COMPANY['en'], 'logo': {'@type': 'ImageObject', 'url': 'https://%s/assets/logo.svg' % S['domain']}},
           'articleSection': n['cat'] if not en else NEWS_CAT_EN.get(n['cat'], n['cat'])}]
    return page_html(c, title, desc, kw, body, jsonld=ld, page_type='article', og_image='b/%s.jpg' % banner_name(D, 'news'))


# --------------------------------------------------------------------------------------
# FAQ
# --------------------------------------------------------------------------------------
def gen_faq(c):
    D = c.D
    en = is_en(c)
    S = D.SITE
    title = ('%s常见问题_选型_价格_交期_使用维护 - 济南能华机电' % S['cn']) if not en else ('FAQ – %s | NENGHUA POWER' % SUB_LABEL_EN[S['sub']])
    desc = ('能华机电%s常见问题：如何选型、价格与交期、定制与通讯、使用与维护。' % S['cn']) if not en else ('Frequently asked questions about NENGHUA POWER %s: selection, customisation, documentation and quotations.' % S['en_name'])
    kw = ('%s常见问题,%s选型,%s价格' % (S['cn'], S['cn'], S['cn'])) if not en else (S['en_name'] + ' FAQ')
    body = _banner(c, 'faq', '常见问题' if not en else 'FAQ', S['en_name'])
    body += crumb_html(c, [('常见问题' if not en else 'FAQ', None)])
    if not en:
        fl = faq_list(D)
        cats = faq_cats(D)
        pills = ['<button type="button" class="pill on" data-cat="all">全部</button>'] + ['<button type="button" class="pill" data-cat="%s">%s</button>' % (e(x), e(x)) for x in cats]
        secs = []
        for cat in cats:
            qs = ''.join('<details class="faq"><summary>%s</summary><div class="ans">%s</div></details>' % (e(q), e(a)) for cc, q, a in fl if cc == cat)
            secs.append('<div class="faq-sec" data-cat-item="%s"><h2>%s</h2>%s</div>' % (e(cat), e(cat), qs))
        body += '<section class="sec" style="padding-top:44px"><div class="wrap" style="max-width:960px"><div class="pills" data-filter-group>%s</div>%s' \
                '<div class="nempty">暂无该分类内容</div></div></section>' % (''.join(pills), ''.join(secs))
        ld_faq = {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
            {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for cc, q, a in fl]}
    else:
        qs = ''.join('<details class="faq"><summary>%s</summary><div class="ans">%s</div></details>' % (e(q), e(a)) for q, a in EN_FAQ)
        body += '<section class="sec" style="padding-top:44px"><div class="wrap" style="max-width:960px"><div class="faq-sec">%s</div></div></section>' % qs
        ld_faq = {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
            {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in EN_FAQ]}
    body += cta_html(c) + '<div style="height:50px"></div>'
    ld = [breadcrumb_jsonld(c, [('常见问题' if not en else 'FAQ', '/faq.html')]), ld_faq]
    return page_html(c, title, desc, kw, body, jsonld=ld, og_image='b/faq.jpg')


# --------------------------------------------------------------------------------------
# About
# --------------------------------------------------------------------------------------
def gen_about(c):
    D = c.D
    en = is_en(c)
    S = D.SITE
    A = D.ABOUT
    title = ('关于能华_%s厂家简介 - 济南能华机电设备有限公司' % S['cn']) if not en else ('About NENGHUA POWER – %s Manufacturer' % SUB_LABEL_EN[S['sub']])
    desc = (A['lead'][:120]) if not en else A['en_lead'][:155]
    kw = ('关于能华,%s厂家,%s生产厂家,济南能华机电设备有限公司' % (S['cn'], S['cn'])) if not en else 'NENGHUA POWER, about, manufacturer'
    body = _banner(c, 'about', '关于能华' if not en else 'About Us', S['en_name'])
    body += crumb_html(c, [('关于我们' if not en else 'About Us', None)])
    prose = '<p>%s</p>' % e(A['en_lead'] if en else A['lead'])
    secs = A['en_sections'] if en else A['sections']
    for st, items in secs:
        if st in ('联系方式', 'Contact') and not items:
            continue
        if st in ('联系方式', 'Contact') and items and isinstance(items[0], str) and ('0531' in items[0] or '地址' in items[0]):
            continue
        prose += '<h2>%s</h2>' % e(st)
        if isinstance(items, str):
            prose += '<p>%s</p>' % e(items)
        elif isinstance(items, (list, tuple)):
            if items and isinstance(items[0], str):
                prose += '<ul>%s</ul>' % ''.join('<li>%s</li>' % e(x) for x in items)
            else:
                prose += ''.join('<p>%s</p>' % e(x) for x in items)
    side = ('<dl><dt>%s</dt><dd>%s</dd><dt>%s</dt><dd>%s</dd><dt>%s</dt><dd><a href="tel:%s">%s</a></dd>'
            '<dt>%s</dt><dd>%s / WeChat：%s</dd><dt>WhatsApp</dt><dd><a href="https://wa.me/%s" target="_blank" rel="noopener">%s</a></dd>'
            '<dt>Email</dt><dd><a href="mailto:%s">%s</a></dd><dt>%s</dt><dd>%s</dd><dt>%s</dt><dd>%s %s</dd></dl>') % (
        '公司名称' if not en else 'Company', e(COMPANY['name'] if not en else COMPANY['en']),
        '主营' if not en else 'Focus', e(S['cn'] + ' · ' + S['en_name'] if not en else S['en_name']),
        '电话' if not en else 'Tel', COMPANY['tel'], COMPANY['tel'],
        '手机' if not en else 'Mobile', COMPANY['mobile'], COMPANY['mobile'],
        COMPANY['whatsapp'].lstrip('+'), COMPANY['whatsapp'],
        COMPANY['email'], COMPANY['email'],
        '地址' if not en else 'Address', e(COMPANY['addr'] if not en else COMPANY['addr_en']),
        '邮编' if not en else 'Postcode', COMPANY['postcode'], '· ' + (COMPANY['hours'] if not en else COMPANY['hours_en']))
    group_cards = ''.join(
        '<li><a href="%s"%s><b>%s</b><span>%s</span></a></li>' % (
            e(c.href('/index.html')) if sid == S['sub'] else e(url + ('en/index.html' if en else 'index.html')),
            '' if sid == S['sub'] else ' rel="noopener"', e(enname if en else zh), e('Current site' if en else '当前站点') if sid == S['sub'] else e('https://' + url.split('//')[1].rstrip('/')))
        for sid, zh, enname, url in SITE_GROUP)
    body += ('<section class="sec" style="padding-top:48px"><div class="wrap"><div class="about-grid"><div class="prose">%s</div>'
             '<aside class="about-side"><h3>%s</h3>%s<div style="margin-top:18px"><a class="btn btn-blue" style="width:100%%" href="%s">%s</a></div></aside></div>'
             '<div class="prose" style="margin-top:34px"><h2>%s</h2><ul class="grp-links">%s</ul></div></div></section>') % (
        prose, '联系我们' if not en else 'Contact', side, e(c.href('/contact.html')), '获取选型与报价' if not en else 'Request a quote',
        '能华电源站群' if not en else 'NENGHUA Power sites', group_cards)
    body += cta_html(c) + '<div style="height:50px"></div>'
    ld = [breadcrumb_jsonld(c, [('关于我们' if not en else 'About Us', '/about.html')]), org_jsonld(c)]
    return page_html(c, title, desc, kw, body, jsonld=ld, og_image='b/about.jpg')


# --------------------------------------------------------------------------------------
# Contact
# --------------------------------------------------------------------------------------
def gen_contact(c):
    D = c.D
    en = is_en(c)
    S = D.SITE
    title = ('联系我们_%s选型报价_济南能华机电设备有限公司' % S['cn']) if not en else ('Contact NENGHUA POWER – %s Quotation' % SUB_LABEL_EN[S['sub']])
    desc = ('联系济南能华机电设备有限公司：电话 %s，手机/微信 %s，地址 %s。提供%s选型、报价与技术支持。' % (COMPANY['tel'], COMPANY['mobile'], COMPANY['addr'], S['cn'])) if not en else \
        ('Contact NENGHUA POWER: tel %s, mobile/WeChat %s, e-mail %s, %s.' % (COMPANY['tel'], COMPANY['mobile'], COMPANY['email'], COMPANY['addr_en']))
    kw = ('联系我们,%s报价,%s选型,济南能华机电电话' % (S['cn'], S['cn'])) if not en else 'contact NENGHUA POWER, quotation'
    cards = [
        (ui('phone'), '电话' if not en else 'Tel', COMPANY['tel'], 'tel:' + COMPANY['tel'], '周一至周六 ' + COMPANY['hours'].split(' ')[1] if not en else COMPANY['hours_en']),
        (ui('chat'), '手机 / 微信同号' if not en else 'Mobile / WeChat', COMPANY['mobile'], None, '扫码加微信发型号' if not en else 'Scan WeChat QR to chat'),
        (ui('send'), 'WhatsApp', COMPANY['whatsapp'], 'https://wa.me/' + COMPANY['whatsapp'].lstrip('+'), '海外客户联系' if not en else 'For overseas customers'),
        (ui('mail'), '邮箱' if not en else 'Email', COMPANY['email'], 'mailto:' + COMPANY['email'], '选型清单与图纸可发邮箱' if not en else 'Send load lists and drawings'),
        (ui('pin'), '地址' if not en else 'Address', COMPANY['addr'] if not en else COMPANY['addr_en'], None, ('邮编 ' + COMPANY['postcode']) if not en else 'Postcode ' + COMPANY['postcode']),
        (ui('clock'), '工作时间' if not en else 'Hours', COMPANY['hours'] if not en else COMPANY['hours_en'], None, '其他时间请留言微信' if not en else 'Leave a message on WeChat outside hours'),
    ]
    info = ''.join('<div class="info-card"><div class="ic">%s</div><div><span>%s</span><b>%s</b><small>%s</small></div></div>' % (
        ic, e(lab), ('<a href="%s">%s</a>' % (e(link), e(val))) if link else e(val), e(note)) for ic, lab, val, link, note in cards)
    opts = '<option value="">%s</option>' % ('请选择产品系列 / Select a series' if en else '请选择产品系列')
    for s in D.SERIES:
        opts += '<option value="%s">%s %s</option>' % (e(s['code']), e(s['code']), e(s['en_name'] if en else s['name']))
    if en:
        form = ('<form class="cform cform-el" data-mail="%s"><h3>Send an enquiry</h3><p class="tip">Fill in the form and your e-mail client will open with the enquiry prepared; or call / WeChat us directly.</p>'
                '<div class="row"><label>Name<input name="name" required placeholder="Your name"></label><label>Phone / WhatsApp<input name="tel" required placeholder="+86 ..."></label></div>'
                '<div class="row"><label>E-mail<input type="email" name="email" placeholder="name@company.com"></label><label>Company<input name="company" placeholder="Company name"></label></div>'
                '<label>Product<select name="product">%s</select></label>'
                '<label>Requirement<textarea name="message" placeholder="Load type, rated power, input voltage, required output voltage and frequency, site conditions ..."></textarea></label>'
                '<button class="btn btn-blue" type="submit">Send enquiry</button><div class="ok">Your e-mail client has been opened. If nothing happened, please e-mail %s directly.</div></form>') % (
            e(COMPANY['email']), opts.replace('请选择产品系列 / Select a series', 'Select a series'), e(COMPANY['email']))
    else:
        form = ('<form class="cform cform-el" data-mail="%s"><h3>在线询价</h3><p class="tip">填写需求后将自动打开您的邮件客户端并生成询价邮件；也可以直接电话或微信联系我们。</p>'
                '<div class="row"><label>姓名<input name="name" required placeholder="您的称呼"></label><label>电话 / 微信<input name="tel" required placeholder="手机或微信号"></label></div>'
                '<div class="row"><label>邮箱<input type="email" name="email" placeholder="name@company.com"></label><label>公司<input name="company" placeholder="公司名称"></label></div>'
                '<label>意向产品<select name="product">%s</select></label>'
                '<label>需求描述<textarea name="message" placeholder="负载类型、额定功率、输入电压、需要的输出电压与频率、使用现场条件等"></textarea></label>'
                '<button class="btn btn-blue" type="submit">提交并生成询价邮件</button><div class="ok">已为您打开邮件客户端，如未弹出请直接发送邮件至 %s。</div></form>') % (
            e(COMPANY['email']), opts, e(COMPANY['email']))
    qrs = ('<div class="qr-cards"><div class="qr-card"><img src="%s" alt="%s" width="168" height="168"><b>%s</b><span>%s</span></div>'
           '<div class="qr-card"><img src="%s" alt="%s" width="168" height="168"><b>%s</b><span>%s</span></div></div>') % (
        e(c.qr_wechat()), '客服微信' if not en else 'WeChat', '客服微信' if not en else 'WeChat', ('手机/微信同号 ' + COMPANY['mobile']) if not en else 'Mobile / WeChat ' + COMPANY['mobile'],
        e(c.qr_site()), '官网二维码' if not en else 'Website', '官网二维码' if not en else 'Website', 'https://' + S['domain'] + '/' if not en else 'https://' + S['domain'] + '/')
    addr_note = ('<div class="map-card"><h4>到访与寄样</h4><p>公司地址：%s（邮编 %s）。来访请提前电话预约；寄送设备样品或负载清单时请注明联系人、型号与回寄地址。</p></div>' % (e(COMPANY['addr']), COMPANY['postcode'])) if not en else \
        ('<div class="map-card"><h4>Visit us</h4><p>%s, postcode %s. Please call in advance to arrange a visit.</p></div>' % (e(COMPANY['addr_en']), COMPANY['postcode']))
    body = _banner(c, 'contact', '联系我们' if not en else 'Contact Us', S['en_name'])
    body += crumb_html(c, [('联系我们' if not en else 'Contact', None)])
    body += '<section class="sec" style="padding-top:44px"><div class="wrap"><div class="info-cards">%s</div><div class="contact-grid">%s<div><div>%s</div>%s</div></div></div></section>' % (
        info, form, qrs, addr_note)
    body += '<div style="height:40px"></div>'
    ld = [breadcrumb_jsonld(c, [('联系我们' if not en else 'Contact', '/contact.html')]),
          {'@context': 'https://schema.org', '@type': 'ContactPage', 'name': title, 'url': c.abs(),
           'mainEntity': {'@type': 'Organization', 'name': COMPANY['name'] if not en else COMPANY['en'], 'telephone': COMPANY['tel'], 'email': COMPANY['email'],
                          'address': {'@type': 'PostalAddress', 'streetAddress': COMPANY['addr'] if not en else COMPANY['addr_en'], 'addressCountry': 'CN', 'postalCode': COMPANY['postcode']}}}]
    return page_html(c, title, desc, kw, body, jsonld=ld, og_image='b/contact.jpg')


def gen_404(c):
    en = is_en(c)
    c.path = '404.html'
    c.depth = 1 if en else 0
    title = '页面未找到 404 - 济南能华机电' if not en else 'Page not found 404 – NENGHUA POWER'
    body = ('<section class="e404"><div class="wrap"><b>404</b><h1>%s</h1><p>%s</p><div style="display:flex;gap:12px;justify-content:center;flex-wrap:wrap">'
            '<a class="hbtn" href="%s">%s</a><a class="hbtn ghost" style="color:#0d4db8;border-color:#b9d1f5" href="%s">%s</a></div></div></section>') % (
        '抱歉，您访问的页面不存在或已移动' if not en else 'Sorry, the page you requested could not be found',
        '请检查网址，或从首页、产品中心重新进入。' if not en else 'Please check the URL or start again from the home page or products.',
        e(c.href('/index.html')), '返回首页' if not en else 'Back to home', e(c.href('/products/index.html')), '查看产品中心' if not en else 'View products')
    return page_html(c, title, ('404 - 页面未找到' if not en else '404 - Page not found'), '404', body, noindex=True)