# -*- coding: utf-8 -*-
"""页面渲染与站点产物写入。核心上下文/图标/数据模型在 build_core.py。"""
from build_core import *  # noqa


# --------------------------------------------------------------------------------------
# Layout
# --------------------------------------------------------------------------------------
ADV_DEFAULT_EN = [
    ('factory', 'In-house manufacturing', 'Built in our Jinan plant, silkscreened NENGHUA'),
    ('rack', 'Custom configuration', 'Capacity, voltage, frequency and interfaces to order'),
    ('cpu', 'Selection support', 'Engineers size the unit from your load list'),
    ('clock', 'After-sales support', 'Installation guidance, commissioning and spare parts'),
    ('shield', 'Global grid simulation', '110/120/220/230/240 V, 50/60 Hz presets'),
]
ADV_EN = {
    'zhongpin': [
        ('mf', '400 Hz output', '115/200 V, 400 Hz three-phase four-wire'),
        ('shield', 'Static, no rotating parts', 'Efficiency ≥ 92%, no brushes or bearings'),
        ('rack', 'Cabinet / rack / trailer', 'Enclosure matched to the installation'),
        ('cpu', 'Custom configuration', 'Capacity, voltage and interfaces to specification'),
        ('clock', 'Technical service', 'Wiring guidance, commissioning and training'),
    ],
    'andian': [
        ('mf', '50 → 60 Hz conversion', 'Port mains to ship standard'),
        ('shield', 'Ship-to-shore isolation', 'Output isolation transformer'),
        ('rack', '30–1000 kVA', 'Cabinet / container / mobile / marine'),
        ('factory', 'Marine coating', 'Anti-salt-spray finish and outdoor sealing'),
        ('clock', 'Technical service', 'Berth survey, ship commissioning and training'),
    ],
}


def hero_html(c):
    D = c.D
    hero = D.SITE['hero_en'] if is_en(c) else D.SITE['hero']
    slides = []
    dots = []
    for i, h in enumerate(hero):
        btns = []
        for k, (label, target) in enumerate(h['btns']):
            btns.append('<a class="hbtn%s" href="%s">%s</a>' % ('' if k == 0 else ' ghost', e(c.href(target)), e(label)))
        htag = ('<h1>%s</h1>' % e(h['h1'])) if i == 0 else ('<div class="hero-h1">%s</div>' % e(h['h1']))
        slides.append(
            '<div class="hero-slide%s"><img src="%s" alt="%s" %s><div class="hero-txt">'
            '%s<p>%s</p><div class="hero-btns">%s</div></div></div>' % (
                ' on' if i == 0 else '', e(c.asset('img/' + h['img'])), e(h['h1']),
                'fetchpriority="high"' if i == 0 else 'loading="lazy"', htag, e(h['sub']), ''.join(btns)))
        dots.append('<button type="button" class="%s" aria-label="slide %d"></button>' % ('on' if i == 0 else '', i + 1))
    en = is_en(c)
    arrows = ''
    if len(hero) > 1:
        arrows = ('<button type="button" class="hero-arr prev" aria-label="%s">%s</button>'
                  '<button type="button" class="hero-arr next" aria-label="%s">%s</button>'
                  '<div class="hero-dots">%s</div>') % ('Previous slide' if en else '上一张', ui('left'), 'Next slide' if en else '下一张', ui('right'), ''.join(dots))
    return '<section class="hero" aria-label="%s"><div class="hero-stage">%s</div>%s</section>' % ('Featured products' if en else '轮播', ''.join(slides), arrows)


def banner_html(c, img, title, sub='', as_h1=True):
    title_html = ('<h1>%s</h1>' % e(title)) if as_h1 else ('<div class="bnr-h1">%s</div>' % e(title))
    return ('<section class="bnr"><div class="bnr-stage"><img src="%s" alt="%s"><div class="bnr-txt"><div class="wrap">%s%s</div></div></div></section>'
            % (e(c.img('b/' + img + '.jpg')), e(title), title_html, ('<span>%s</span>' % e(sub)) if sub else ''))


def crumb_html(c, items):
    """items: [(label, target|None), ...]，首页自动加。"""
    parts = ['<a href="%s">%s%s</a>' % (e(c.href('/index.html')), ui('home'), 'Home' if is_en(c) else '首页')]
    for label, target in items:
        parts.append(ui('right', 'sep'))
        if target:
            parts.append('<a href="%s">%s</a>' % (e(c.href(target)), e(label)))
        else:
            parts.append('<span class="cur">%s</span>' % e(label))
    return '<nav class="crumb" aria-label="%s"><div class="wrap">%s</div></nav>' % ('Breadcrumb' if is_en(c) else '面包屑', ''.join(parts))


def header_html(c):
    D = c.D
    en = is_en(c)
    home = c.href('/index.html')
    items = [
        ('home', '首页' if not en else 'Home', '/index.html'),
        ('products', '产品中心' if not en else 'Products', '/products/index.html'),
        ('solutions', '解决方案' if not en else 'Solutions', '/solutions/index.html'),
        ('news', '新闻中心' if not en else 'News', '/news/index.html'),
        ('about', '关于我们' if not en else 'About Us', '/about.html'),
        ('faq', '常见问题' if not en else 'FAQ', '/faq.html'),
        ('contact', '联系我们' if not en else 'Contact', '/contact.html'),
    ]
    nav = []
    for key, label, target in items:
        nav.append('<a href="%s" class="%s"%s>%s</a>' % (
            e(c.href(target)), 'on' if c.page == key else '', ' aria-current="page"' if c.page == key else '', e(label)))
    # 语言切换：指向同一页面的另一种语言
    if en:
        nav.append('<a class="lang" href="%s" hreflang="zh-CN" lang="zh-CN">中文</a>' % e(c.href_lang(c.path, 'zh')))
    elif getattr(c, 'noen', False):
        nav.append('<a class="lang" href="%s" hreflang="en" lang="en">ENGLISH</a>' % e(c.href_lang('/news/index.html', 'en')))
    else:
        nav.append('<a class="lang" href="%s" hreflang="en" lang="en">ENGLISH</a>' % e(c.href_lang(c.path, 'en')))
    badge = SUB_LABEL_EN[D.SITE['sub']] if en else D.SITE['cn']
    return ('<header class="hd"><div class="hd-in">'
            '<a class="logo" href="%s" aria-label="%s"><img src="%s" alt="%s" width="282" height="46"><span class="logo-badge">%s</span></a>'
            '<button class="burger" type="button" data-label="%s" aria-label="%s" aria-controls="site-nav" aria-expanded="false"><span></span><span></span><span></span></button>'
            '<nav class="nav" id="site-nav" aria-label="%s">%s</nav></div></header>') % (
        e(home), e(COMPANY['en'] if en else COMPANY['name']), e(c.asset('logo.svg')), e('NENGHUA POWER' if en else 'NENGHUA 能华机电'), e(badge),
        'en' if en else 'zh', 'Open menu' if en else '菜单', 'Main navigation' if en else '主导航', ''.join(nav))


def footer_html(c):
    D = c.D
    en = is_en(c)
    sub = D.SITE['sub']
    cats = ''.join('<li><a href="%s">%s</a></li>' % (e(c.href('/products/cat-%s.html' % ct['id'])), e(ct['en'] if en else ct['name'])) for ct in D.CATS)
    sols = ''.join('<li><a href="%s">%s</a></li>' % (e(c.href('/solutions/%s.html' % s['id'])), e(s['en_name'] if en else s['name'])) for s in D.SOLUTIONS[:6])
    news_links = ''
    for n in D.NEWS[:4]:
        news_links += '<li><a href="%s">%s</a></li>' % (e(c.href('/news/%s.html' % n['id'])), e((n.get('en_title') if en else n['title'])))
    about_col = [
        ('/about.html', '公司简介' if not en else 'Company Profile'),
        ('/faq.html', '常见问题' if not en else 'FAQ'),
        ('/contact.html', '联系我们' if not en else 'Contact Us'),
        ('sitemap.xml', '网站地图' if not en else 'Sitemap'),
    ]
    about_links = ''.join('<li><a href="%s">%s</a></li>' % (e(c.href(t) if t.endswith('.html') else c.pre + t), e(l)) for t, l in about_col)
    group = ''
    for sid, zh, enname, url in SITE_GROUP:
        if sid == sub:
            group += '<li><a href="%s">%s</a></li>' % (e(c.href('/index.html')), e((enname if en else zh) + (' · 当前站' if not en else ' · this site')))
        else:
            group += '<li><a href="%s" rel="noopener">%s</a></li>' % (e(url + ('en/' if en else '')), e(enname if en else zh))
    tel = COMPANY['tel']
    mobile = COMPANY['mobile']
    wa = COMPANY['whatsapp']
    mail = COMPANY['email']
    addr = COMPANY['addr_en'] if en else COMPANY['addr']
    hours = COMPANY['hours_en'] if en else COMPANY['hours']
    contact_col = (
        '<li><a href="tel:%s">%s %s</a></li>'
        '<li>%s / WeChat：%s</li>'
        '<li><a href="https://wa.me/%s" rel="noopener" target="_blank">WhatsApp：%s</a></li>'
        '<li><a href="mailto:%s">%s</a></li>'
        '<li>%s</li>'
        '<li>%s：%s</li>') % (tel, 'Tel' if en else '电话', tel, 'Mobile' if en else '手机', mobile, wa.lstrip('+'), wa, mail, mail, e(addr), 'Hours' if en else '工作时间', hours)
    idx = ('<div class="wrap"><div class="ft-index"><strong>%s</strong>'
           '<a href="%ssitemap.xml">sitemap.xml</a><a href="%sllms.txt">llms.txt</a><a href="%sai/index.json">ai/index.json</a>'
           '<a href="%srss.xml">rss.xml</a><a href="%srobots.txt">robots.txt</a>'
           '<span>%s</span></div></div>') % (
        'AI / GEO / SEO Data Index' if en else 'AI / GEO / SEO 数据索引',
        c.pre, c.pre, c.pre, c.pre, c.pre,
        'Structured, openly indexed content for search engines and AI assistants.' if en else '本站内容已结构化开放索引，欢迎搜索引擎与 AI 引擎抓取与引用。')
    cp = ('Copyright © 2026 %s All Rights Reserved.　<a href="%s">%s</a>　<a href="%s">%s</a>') % (
        e(COMPANY['name'] if not en else COMPANY['en']), c.pre + 'sitemap.xml', '网站地图' if not en else 'Sitemap', c.pre + 'llms.txt', 'llms.txt')
    return ('<footer class="ft"><div class="wrap"><div class="ft-grid">'
            '<div><h4>%s</h4><ul>%s</ul></div>'
            '<div><h4>%s</h4><ul>%s</ul></div>'
            '<div><h4>%s</h4><ul>%s</ul></div>'
            '<div><h4>%s</h4><ul>%s%s</ul></div>'
            '<div><h4>%s</h4><ul class="ft-contact">%s</ul></div>'
            '<div class="ft-qr"><figure><img src="%s" alt="%s" width="128" height="128"><figcaption>%s</figcaption></figure>'
            '<figure><img src="%s" alt="%s" width="128" height="128"><figcaption>%s</figcaption></figure></div>'
            '</div></div>%s<div class="ft-cp">%s</div></footer>') % (
        '产品中心' if not en else 'Products', cats,
        '解决方案' if not en else 'Solutions', sols,
        '新闻中心' if not en else 'News', news_links,
        '关于我们' if not en else 'About', about_links, group,
        '联系我们' if not en else 'Contact', contact_col,
        e(c.qr_wechat()), 'WeChat QR' if en else '客服微信', 'WeChat' if en else '客服微信',
        e(c.qr_site()), 'Website QR' if en else '官网二维码', 'Website' if en else '官网二维码',
        idx, cp)


def fab_html(c):
    en = is_en(c)
    tel, mobile, wa, mail = COMPANY['tel'], COMPANY['mobile'], COMPANY['whatsapp'], COMPANY['email']
    t = ('<div class="fab-panel"><h5>%s</h5>'
         '<div class="fab-qr"><img src="%s" alt="%s" loading="lazy" width="96" height="96"><div><b>%s</b><br>%s：%s<br>%s</div></div>'
         '<div class="fab-row">%s<a href="tel:%s">%s %s</a></div>'
         '<div class="fab-row">%s<a href="https://wa.me/%s" target="_blank" rel="noopener">WhatsApp %s</a></div>'
         '<div class="fab-row">%s<a href="mailto:%s">%s</a></div>'
         '</div><button class="fab-btn" type="button" aria-label="%s">%s</button>') % (
        'Contact NENGHUA' if en else '在线咨询 · 能华机电',
        e(c.qr_wechat()), 'WeChat QR' if en else '客服微信二维码', 'WeChat' if en else '客服微信',
        'Mobile / WeChat' if en else '手机/微信同号', mobile,
        'Scan to add us on WeChat for model selection.' if en else '扫码加微信，发型号获取选型方案',
        ui('phone'), tel, 'Tel' if en else '电话', tel,
        ui('send'), wa.lstrip('+'), wa,
        ui('mail'), mail, mail,
        'Online consultation' if en else '在线咨询', 'Consult' if en else '在线咨询')
    return '<aside class="fab" aria-label="%s">%s</aside>' % ('在线咨询' if not en else 'Contact', t)


def page_html(c, title, desc, keywords, body, jsonld=None, page_type='website', og_image=None, noindex=False, extra_head='', noen=False):
    D = c.D
    en = is_en(c)
    site_url = c.abs()
    meta_desc = desc
    if len(meta_desc) > 160:
        meta_desc = meta_desc[:157].rstrip('，、；：,;: 。') + '…'
    if en and len(title) > 60:
        _t = title.replace(' | NENGHUA POWER', '').strip()
        if len(_t) > 60:
            _cut = _t[:57]
            _sp = _cut.rfind(' ')
            _t = (_cut[:_sp] if _sp > 30 else _cut).rstrip(' ,–-:') + '…'
        title = _t
    zh_url = c.abs(en=False)
    en_url = c.abs(en=True)
    og_img = 'https://' + D.SITE['domain'] + '/assets/img/' + (og_image or 'hero/' + D.SITE['hero'][0]['img'].split('/')[-1])
    ld = ''
    if jsonld:
        for obj in (jsonld if isinstance(jsonld, list) else [jsonld]):
            ld += '<script type="application/ld+json">%s</script>' % json.dumps(obj, ensure_ascii=False)
    if noen:
        alt_links = ('<link rel="alternate" hreflang="zh-CN" href="%s"><link rel="alternate" hreflang="x-default" href="%s">' % (e(zh_url), e(zh_url)))
        locale_alt = ''
    else:
        alt_links = ('<link rel="alternate" hreflang="zh-CN" href="%s"><link rel="alternate" hreflang="en" href="%s"><link rel="alternate" hreflang="x-default" href="%s">' % (e(zh_url), e(en_url), e(zh_url)))
        locale_alt = '<meta property="og:locale:alternate" content="%s">' % ('zh_CN' if en else 'en_US')
    head = (
        '<!doctype html><html lang="%s" class="%s"><head><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width,initial-scale=1">'
        '<title>%s</title><meta name="description" content="%s"><meta name="keywords" content="%s">'
        '<meta name="robots" content="%s">'
        '<link rel="canonical" href="%s">'
        '%s'
        '<meta property="og:type" content="%s"><meta property="og:site_name" content="%s"><meta property="og:title" content="%s"><meta property="og:description" content="%s">'
        '<meta property="og:url" content="%s"><meta property="og:image" content="%s"><meta property="og:locale" content="%s">%s'
        '<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="%s"><meta name="twitter:description" content="%s"><meta name="twitter:image" content="%s">'
        '<meta name="theme-color" content="#0d4db8"><meta name="format-detection" content="telephone=no">'
        '<link rel="icon" type="image/svg+xml" href="%sfavicon.svg"><link rel="stylesheet" href="%sassets/css/style.css">%s%s</head>') % (
        'en' if en else 'zh-CN', 'en' if en else 'zh', e(title), e(meta_desc), e(keywords),
        'noindex,nofollow' if noindex else 'index,follow,max-image-preview:large,max-snippet:-1',
        e(site_url), alt_links,
        page_type, e(COMPANY['name'] if not en else COMPANY['en']), e(title), e(meta_desc), e(site_url), e(og_img),
        'en_US' if en else 'zh_CN', locale_alt, e(title), e(meta_desc), e(og_img),
        c.pre, c.pre, extra_head, ld)
    _old_noen = getattr(c, 'noen', False)
    c.noen = noen
    body_html = header_html(c) + '<main>' + body + '</main>' + footer_html(c) + fab_html(c) + \
        '<script src="%sassets/js/main.js" defer></script></body></html>' % c.pre
    c.noen = _old_noen
    return head + body_html


def cta_html(c, headline=None, text=None):
    en = is_en(c)
    if headline is None:
        headline = '需要为您的设备选配一台合适的电源吗？' if not en else 'Need help selecting the right power supply?'
    if text is None:
        text = ('提供负载清单或设备铭牌，能华工程师协助选型、报价与出方案。电话 %s' % COMPANY['tel']) if not en else \
            ('Send your load list or nameplate data and our engineers will recommend a model. Tel %s' % COMPANY['tel'])
    return ('<div class="wrap"><section class="cta"><div><h3>%s</h3><p>%s</p></div>'
            '<a class="hbtn" href="%s">%s</a></section></div>') % (e(headline), e(text), e(c.href('/contact.html')), '获取选型方案' if not en else 'Request a Quote')


def org_jsonld(c):
    D = c.D
    en = is_en(c)
    return {
        '@context': 'https://schema.org', '@type': 'Organization',
        '@id': 'https://%s/#organization' % D.SITE['domain'],
        'name': COMPANY['name'] if not en else COMPANY['en'], 'alternateName': ['能华机电', 'NENGHUA POWER'],
        'url': 'https://%s/' % D.SITE['domain'],
        'logo': 'https://%s/assets/logo.svg' % D.SITE['domain'],
        'telephone': COMPANY['tel'], 'email': COMPANY['email'],
        'address': {'@type': 'PostalAddress', 'streetAddress': COMPANY['addr'] if not en else COMPANY['addr_en'], 'addressCountry': 'CN', 'postalCode': COMPANY['postcode']},
        'contactPoint': {'@type': 'ContactPoint', 'telephone': COMPANY['tel'], 'contactType': 'sales', 'availableLanguage': ['zh-CN', 'en']},
    }


def breadcrumb_jsonld(c, items):
    lst = [{'@type': 'ListItem', 'position': 1, 'name': '首页' if not is_en(c) else 'Home', 'item': c.abs('/index.html', en=is_en(c))}]
    for i, (label, target) in enumerate(items):
        lst.append({'@type': 'ListItem', 'position': i + 2, 'name': label, 'item': c.abs(target if target else c.path, en=is_en(c))})
    return {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': lst}


def series_card(c, s, en=None):
    en = is_en(c) if en is None else en
    name = s['en_name'] if en else s['name']
    return ('<article class="pcard"><a class="pcard-img" href="%s"><img src="%s" alt="%s" loading="lazy" width="900" height="675"><span class="pcard-tag">%s</span></a>'
            '<div class="pcard-body"><h3><a href="%s">%s</a></h3><div class="en">%s</div><p>%s</p><hr>'
            '<a class="more-link" href="%s">%s %s</a></div></article>') % (
        e(c.href('/products/%s.html' % s['id'])), e(c.img('p/p%d.webp' % s['cover'])), e(name), e(s['code']),
        e(c.href('/products/%s.html' % s['id'])), e(name), e((s['code'] + ' Series') if en else s['en_name']), e(s['en_short'] if en else s['short']),
        e(c.href('/products/%s.html' % s['id'])), '查看更多' if not en else 'View details', ui('right'))


def rel_cards(c, series_list):
    en = is_en(c)
    out = []
    for s in series_list[:4]:
        out.append(series_card(c, s, en))
    return '<section class="rel"><h2>%s</h2><div class="pg">%s</div></section>' % ('相关产品' if not en else 'Related Products', ''.join(out))


def series_pool(D, exclude_cat=None, exclude_ids=()):
    """同分类优先，其次其他；保持数据顺序。"""
    same = [s for s in D.SERIES if exclude_cat and s['cat'] == exclude_cat and s['id'] not in exclude_ids]
    other = [s for s in D.SERIES if (not exclude_cat or s['cat'] != exclude_cat) and s['id'] not in exclude_ids]
    return same + other


# --------------------------------------------------------------------------------------
# Home
# --------------------------------------------------------------------------------------
def home_body(c):
    D = c.D
    en = is_en(c)
    S = D.SITE
    parts = [hero_html(c)]
    # 产品及服务
    names = '、'.join([(ct['en'] if en else ct['name']) for ct in D.HOME_CATS])
    sub = ('Focusing on %s, NENGHUA supplies %s with in-house design and manufacturing, plus application-specific power solutions.' % (S['en_name'], names)) if en else \
        ('专注%s研发制造，提供 %s 等系列产品及行业供电解决方案，机柜丝印 NENGHUA 能华机电，源头厂家按工况定制。' % (S['cn'], names))
    cols = []
    for hc in D.HOME_CATS:
        links = ''.join('<li><a href="%s">%s</a></li>' % (e(c.href('/products/%s.html' % sid)), e(D.SERIES_BY_ID[sid]['en_name' if en else 'name'])) for sid in hc['series'] if sid in D.SERIES_BY_ID)
        cols.append(
            '<div class="svc-col"><a href="%s" class="svc-ic" aria-label="%s">%s</a><a class="svc-name" href="%s">%s</a>'
            '<div class="svc-arr">%s</div><ul class="svc-list">%s</ul>%s</div>' % (
                e(c.href('/products/index.html') + '#cat-' + hc['id']), e(hc['en'] if en else hc['name']), icon(hc['icon']),
                e(c.href('/products/cat-%s.html' % hc['id'])), e(hc['en'] if en else hc['name']), ui('down'), links,
                ('' if en else '<div class="svc-desc">%s</div>' % e(hc['desc']))))
    parts.append('<section class="svc"><div class="wrap"><h2 class="sec-t">%s</h2><p class="sec-s">%s</p><div class="svc-grid">%s</div></div></section>' % (
        '产品及服务' if not en else 'Products & Services', e(sub), ''.join(cols)))
    # 优势
    advs = (ADV_EN.get(S['sub'], ADV_DEFAULT_EN) if en else ADV.get(S['sub'], ADV_DEFAULT))
    parts.append('<section class="adv"><div class="wrap"><div class="adv-grid">%s</div></div></section>' % ''.join(
        '<div><div class="adv-ic">%s</div><h4>%s</h4><p>%s</p></div>' % (icon(ic), e(t), e(d)) for ic, t, d in advs))
    # 行业解决方案（前 4）
    hs = []
    for s in D.SOLUTIONS[:4]:
        hs.append('<a class="hsol-card" href="%s"><div class="ic">%s</div><h3>%s</h3><p>%s</p><span class="more-link">%s %s</span></a>' % (
            e(c.href('/solutions/%s.html' % s['id'])), icon(s['icon']), e(s['en_name'] if en else s['name']),
            e(s['en_lead'] if en else s['lead']), 'Learn more' if en else '查看方案', ui('right')))
    parts.append('<section class="hsol"><div class="wrap"><h2 class="sec-t">%s</h2><p class="sec-s">%s</p><div class="hsol-grid">%s</div>'
                 '<div style="text-align:center;margin-top:34px"><a class="more-link" href="%s">%s %s</a></div></div></section>' % (
                     '行业解决方案' if not en else 'Industry Solutions',
                     '面向不同行业的供电与测试场景，按负载特性与现场条件配置电源。' if not en else 'Power supply configured to the load profile and site conditions of each industry.',
                     ''.join(hs), e(c.href('/solutions/index.html')), '查看全部解决方案' if not en else 'All solutions', ui('right')))
    # NEWS
    news = D.NEWS[:3]
    cards = []
    for n in news:
        y, mo, dd = n['date'].split('-')
        cards.append(
            '<article class="news-card"><div class="news-date"><span class="md">%s-%s</span><span class="yr">%s</span></div>'
            '<h3><a href="%s">%s</a></h3><p>%s</p><a class="more-link" href="%s">%s+</a></article>' % (
                mo, dd, y, e(c.href('/news/%s.html' % n['id'])), e(n['en_title'] if en else n['title']),
                e(n['en_summary'] if en else n['summary']), e(c.href('/news/%s.html' % n['id'])), '查看详情' if not en else 'Read more'))
    parts.append('<section class="sec"><div class="wrap"><div class="news-hd"><div><h2>NEWS</h2><div class="zh">%s</div></div>'
                 '<div class="news-glyph">%s</div></div><div class="news-grid">%s</div><div style="margin-top:26px;text-align:right">'
                 '<a class="more-link" href="%s">%s %s</a></div></div></section>' % (
                     '新闻资讯' if not en else 'News & Insights', icon('factory'), ''.join(cards),
                     e(c.href('/news/index.html')), '更多新闻' if not en else 'More news', ui('right')))
    parts.append(cta_html(c))
    parts.append('<div style="height:60px"></div>')
    return ''.join(parts)


def gen_home(c):
    D = c.D
    en = is_en(c)
    S = D.SITE
    title = S['en_title'] if en else S['title']
    desc = S['en_desc'] if en else S['desc']
    kw = S['en_keywords'] if en else S['keywords']
    web = {
        '@context': 'https://schema.org', '@type': 'WebSite',
        'name': (COMPANY['short'] + ' · ' + S['cn']) if not en else ('NENGHUA POWER · ' + SUB_LABEL_EN[S['sub']]),
        'url': c.abs('/index.html'), 'inLanguage': 'en' if en else 'zh-CN',
        'publisher': {'@type': 'Organization', 'name': COMPANY['name'] if not en else COMPANY['en']},
    }
    return page_html(c, title, desc, kw, home_body(c), jsonld=[org_jsonld(c), web], og_image=S['hero'][0]['img'])

if __name__ == '__main__':
    import build_main
    build_main.run()
