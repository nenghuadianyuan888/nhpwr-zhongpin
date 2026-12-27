# -*- coding: utf-8 -*-
"""产品中心 / 分类 / 系列详情 / 型号详情。"""
from build_core import *  # noqa
from build import (banner_html, crumb_html, cta_html, breadcrumb_jsonld, series_card, rel_cards, series_pool,
                   page_html, hero_html, icon, ui, e, is_en, fmt_cap, fmt_cap, series_models)


def _banner(c, name, title, sub='', as_h1=True):
    return banner_html(c, banner_name(c.D, name), title, sub, as_h1=as_h1)


def gen_products_index(c):
    D = c.D
    en = is_en(c)
    S = D.SITE
    title = ('变频电源产品中心_单相/三相/大功率/可编程/400Hz/岸电全系列 - 济南能华机电' if not en else 'Products – Variable Frequency Power Supplies | NENGHUA POWER') if D.SITE['sub'] == 'bianpin' else \
        ('%s产品中心_全系列型号与参数 - 济南能华机电' % S['cn'] if not en else '%s – Products | NENGHUA POWER' % SUB_LABEL_EN[S['sub']])
    desc = ('能华机电%s产品中心，共 %d 大分类、%d 个产品系列、%d 个容量型号，在线查看系列介绍、技术参数与型号。' % (S['cn'], len(D.CATS), len(D.SERIES), len(D.MODELS_BY_ID))) if not en else \
        ('NENGHUA POWER %s product center: %d categories, %d series and %d capacity models with specifications.' % (S['en_name'], len(D.CATS), len(D.SERIES), len(D.MODELS_BY_ID)))
    kw = S['keywords'] + ',' + ','.join(ct['name'] for ct in D.CATS)
    pills = ['<a class="pill on" href="%s">%s</a>' % (e(c.href('/products/index.html')), '全部' if not en else 'All')]
    for ct in D.CATS:
        pills.append('<a class="pill" href="%s">%s</a>' % (e(c.href('/products/cat-%s.html' % ct['id'])), e(ct['en'] if en else ct['name'])))
    grid = ''.join(series_card(c, s, en) for s in D.SERIES)
    body = _banner(c, 'products', '产品中心' if not en else 'Products', S['en_name'])
    body += crumb_html(c, [('产品中心' if not en else 'Products', None)])
    body += ('<section class="sec"><div class="wrap"><div class="pills">%s</div><div class="pg">%s</div>'
             '<div class="note">%s</div></div></section>') % (
        ''.join(pills), grid,
        ('注：以上为能华机电%s各产品系列，点击系列可查看产品描述、卓越优势、技术参数与全部容量型号；具体参数以合同技术协议为准。' % S['cn']) if not en else
        'Note: click any series to view overview, key specifications and all capacity models. Final data is subject to the contract technical agreement.')
    body += cta_html(c)
    body += '<div style="height:50px"></div>'
    ld = [breadcrumb_jsonld(c, [('产品中心' if not en else 'Products', '/products/index.html')]),
          {'@context': 'https://schema.org', '@type': 'CollectionPage', 'name': title, 'description': desc,
           'url': c.abs(), 'isPartOf': {'@type': 'WebSite', 'url': 'https://%s/' % S['domain']}}]
    return page_html(c, title, desc, kw, body, jsonld=ld, page_type='website', og_image='b/products.jpg')


def gen_category(c, ct):
    D = c.D
    en = is_en(c)
    S = D.SITE
    c.path = 'products/cat-%s.html' % ct['id']
    c.depth = 1 + (1 if en else 0)
    cname = ct['en'] if en else ct['name']
    series = [D.SERIES_BY_ID[sid] for sid in ct['series'] if sid in D.SERIES_BY_ID]
    title = ('%s_%s系列型号参数 - 济南能华机电设备有限公司' % (ct['name'], S['cn'])) if not en else ('%s – %s | NENGHUA POWER' % (ct['en'], SUB_LABEL_EN[S['sub']]))
    desc = ('能华机电%s：%s。' % (ct['name'], '；'.join('%s（%s）' % (s['name'], s['short']) for s in series))) if not en else \
        ('NENGHUA POWER %s: %s.' % (ct['en'], '; '.join('%s (%s)' % (s['en_name'], s['en_short']) for s in series)))
    kw = '%s,%s,济南能华机电' % (ct['name'], ','.join(s['name'] for s in series)) if not en else '%s, %s' % (ct['en'], ', '.join(s['en_name'] for s in series))
    pills = ['<a class="pill" href="%s">%s</a>' % (e(c.href('/products/index.html')), '全部' if not en else 'All')]
    for x in D.CATS:
        pills.append('<a class="pill%s" href="%s">%s</a>' % (' on' if x['id'] == ct['id'] else '', e(c.href('/products/cat-%s.html' % x['id'])), e(x['en'] if en else x['name'])))
    grid = ''.join(series_card(c, s, en) for s in series)
    n_models = sum(len(s['caps']) for s in series)
    body = _banner(c, CAT_BANNER[S['sub']][ct['id']], cname, S['en_name'])
    body += crumb_html(c, [('产品中心' if not en else 'Products', '/products/index.html'), (cname, None)])
    body += '<section class="sec"><div class="wrap"><div class="pills">%s</div><div class="pg">%s</div></div></section>' % (''.join(pills), grid)
    intro_items = ''.join(('<li><b><a href="%s">%s</a></b>：%s</li>' if not en else '<li><b><a href="%s">%s</a></b>: %s</li>') % (e(c.href('/products/%s.html' % s['id'])), e(s['en_name'] if en else s['name']), e(s['en_short'] if en else s['short'])) for s in series)
    body += ('<section style="padding-bottom:20px"><div class="wrap"><div class="prose">'
             '<h2>%s</h2><p>%s</p><ul>%s</ul>'
             '<p>%s</p></div></div></section>') % (
        ('%s系列怎么选' % cname) if not en else ('%s series overview' % ct['en']),
        ('能华机电%s共 %d 个系列、%d 个容量型号，覆盖不同安装方式与负载类型。选型时先确认负载类型（阻性、感性、电机、整流性）、额定功率与启动方式，再确认输入电源与需要的输出电压、频率范围。' % (ct['name'], len(series), n_models)) if not en else
        ('NENGHUA POWER offers %d series and %d capacity models in %s. Confirm load type, rated power, starting method, input supply and required output voltage and frequency before selecting.' % (len(series), n_models, ct['en'])),
        intro_items,
        ('不确定选哪一款？把负载清单或设备铭牌发给能华工程师，可协助核算容量并给出型号建议。' if not en else 'Not sure which model fits? Send your load list or nameplate data and our engineers will calculate the capacity and suggest a model.'))
    body += cta_html(c) + '<div style="height:50px"></div>'
    ld = [breadcrumb_jsonld(c, [('产品中心' if not en else 'Products', '/products/index.html'), (cname, '/products/cat-%s.html' % ct['id'])]),
          {'@context': 'https://schema.org', '@type': 'CollectionPage', 'name': title, 'description': desc, 'url': c.abs()}]
    return page_html(c, title, desc, kw, body, jsonld=ld, og_image='p/p%d.webp' % series[0]['cover'])


def _spec_rows(c, s, en):
    rows = s['en_specs'] if en else s['specs']
    return ''.join('<tr><th>%s</th><td>%s</td></tr>' % (e(k), e(v)) for k, v in rows)


def _quick(c, s, en):
    """详情页右上速览：取三条关键规格。"""
    specs = s['en_specs'] if en else s['specs']
    want = ['额定容量', '输出电压', '输出频率', 'Capacity', 'Output voltage', 'Output frequency', 'Output']
    picked = []
    for w in want:
        for k, v in specs:
            if k == w and (k, v) not in picked:
                picked.append((k, v))
                break
        if len(picked) >= 3:
            break
    if len(picked) < 3:
        for kv in specs:
            if kv not in picked:
                picked.append(kv)
            if len(picked) >= 3:
                break
    return ''.join('<div><small>%s</small><b>%s</b></div>' % (e(k), e(v)) for k, v in picked)


def _gallery(c, s, en):
    photos = s['photos']
    main = photos[0]
    alt = (s['en_name'] if en else s['name']) + ' ' + s['code']
    thumbs = ''.join(
        '<button type="button" class="%s" data-src="%s" data-alt="%s" aria-label="%s"><img src="%s" alt="%s" loading="lazy" width="92" height="70"></button>' % (
            'on' if i == 0 else '', e(c.img('p/p%d.webp' % p)), e(alt + ' - %d' % (i + 1)), e(alt), e(c.img('p/p%d.webp' % p)), e(alt))
        for i, p in enumerate(photos))
    return ('<div class="gal"><div class="gal-main"><img src="%s" alt="%s" width="900" height="675"></div>'
            '<div class="gal-thumbs">%s</div></div>') % (e(c.img('p/p%d.webp' % main)), e(alt), thumbs)


def gen_series(c, s):
    D = c.D
    en = is_en(c)
    S = D.SITE
    c.path = 'products/%s.html' % s['id']
    c.depth = 1 + (1 if en else 0)
    ct = cat_of(D, s['cat'])
    cname = ct['en'] if en else ct['name']
    name = s['en_name'] if en else s['name']
    models = series_models(s)
    title = ('%s_%s_%s系列型号参数 - 济南能华机电' % (s['name'], s['code'], S['cn'])) if not en else ('%s (%s) – %s | NENGHUA POWER' % (s['en_name'], s['code'], SUB_LABEL_EN[S['sub']]))
    desc = ((s['lead'][:118]) if not en else (s['en_lead'][:150]))
    kw = (s['name'] + ',' + s['code'] + ',' + s['short'] + ',' + ct['name'] + ',' + S['cn'] + '厂家') if not en else (s['en_name'] + ', ' + s['code'])
    body = _banner(c, s['banner'], name, S['en_name'], as_h1=False)
    body += crumb_html(c, [('产品中心' if not en else 'Products', '/products/index.html'), (cname, '/products/cat-%s.html' % ct['id']), (name, None)])
    lead = s['en_lead'] if en else s['lead']
    body_text = (s['en_body'] if en else s['body'])
    btns = ('<a class="btn btn-blue" href="%s">%s</a><a class="btn btn-line" href="%s">%s</a>') % (
        e(c.href('/contact.html') + '?product=' + urllib.parse.quote(s['code'])), '联系我们' if not en else 'Contact Us',
        '#tabs', '查看技术参数' if not en else 'Specifications')
    body += ('<section><div class="wrap"><div class="pd">%s<div class="pd-info">'
             '<h1>%s</h1><div class="sub">%s · %s</div>'
             '<div class="pd-meta"><div><b>%s：</b><a href="%s">%s</a></div><div><b>%s：</b>%s</div><div><b>%s：</b>%s</div></div>'
             '<div class="pd-kw">%s：%s</div>'
             '<div class="pd-cta">%s</div><div class="pd-quick">%s</div></div></div>') % (
        _gallery(c, s, en),
        e(name), e(s['code']), e(s['en_short'] if en else s['short']),
        '所属分类' if not en else 'Category', e(c.href('/products/cat-%s.html' % ct['id'])), e(cname),
        '产品型号' if not en else 'Model code', (e(s['code'] + ' 系列（%d 个容量型号）' % len(models)) if not en else e('%s series (%d models)' % (s['code'], len(models)))),
        '输出容量' if not en else 'Capacity range', e((s['en_short'] if en else s['short']).split('·')[0].strip()),
        '关键词' if not en else 'Keywords', e(s['name'] + ' ' + s['code'] if not en else s['en_name'] + ' ' + s['code']),
        btns, _quick(c, s, en))
    # tabs
    apps = s.get('apps', [])
    if en:
        app_links = ''
        for label, link in apps:
            sid = link.rstrip('/').split('/')[-1].replace('.html', '')
            so = sol_of(D, sid)
            app_links += '<a href="%s">%s</a>' % (e(c.href('/solutions/%s.html' % sid)), e(so['en_name'] if so else label))
        feats = s['en_features'] or s['features']
        pane1 = '<p>%s</p>%s<p><b>%s</b></p><div class="apps-links">%s</div>' % (
            e(lead), ''.join('<p>%s</p>' % e(p) for p in body_text), 'Typical applications', app_links)
        pane2 = '<div class="ft-cards">%s</div>' % ''.join(
            '<div class="ft-card"><b>%s</b><p>%s</p></div>' % (e(t), e(d)) for t, d in feats)
        rows = _spec_rows(c, s, True)
        mrows = ''.join('<tr><td><a href="%s">%s</a></td><td>%s</td><td>%s A</td></tr>' % (
            e(c.href('/products/%s.html' % m['slug'])), e(m['id']), e(fmt_cap(m['cap'])), e(m['cur'])) for m in models)
        pane3 = ('<div class="tbl-wrap"><table class="tbl">%s</table></div>'
                 '<h3 style="margin:26px 0 12px;font-size:18px">Models and rated current</h3>'
                 '<div class="tbl-wrap"><table class="tbl"><thead><tr><th>Model</th><th>Capacity</th><th>Rated output current</th></tr></thead><tbody>%s</tbody></table></div>'
                 '<div class="note">Note: the data above are typical values of the series; final values are subject to the contract technical agreement. For a detailed Chinese datasheet, <a href="%s" style="color:#1a6fd4;text-decoration:underline">view the Chinese series page</a>.</div>') % (
            rows, mrows, e(c.href('/products/%s.html' % s['id'])))
        tabs = ('<div class="tabs" id="tabs" data-tabs><div class="tab-hd" role="tablist"><button type="button" class="on" role="tab">Overview</button>'
                '<button type="button" role="tab">Highlights</button><button type="button" role="tab">Specifications</button></div>'
                '<div class="tab-pane on">%s</div><div class="tab-pane">%s</div><div class="tab-pane">%s</div></div>') % (pane1, pane2, pane3)
    else:
        app_links = ''.join('<a href="%s">%s</a>' % (e(c.href(link)), e(label)) for label, link in apps)
        pane1 = '<p>%s</p>%s<p class="apps-title">应用场景：</p><div class="apps-links">%s</div>' % (
            e(lead), ''.join('<p>%s</p>' % e(p) for p in body_text), app_links)
        pane2 = '<div class="ft-cards">%s</div>' % ''.join('<div class="ft-card"><b>%s</b><p>%s</p></div>' % (e(t), e(d)) for t, d in s['features'])
        mrows = ''.join('<tr><td><a href="%s">%s</a></td><td>%s</td><td>约 %s A</td></tr>' % (
            e(c.href('/products/%s.html' % m['slug'])), e(m['id']), e(fmt_cap(m['cap'])), e(m['cur'])) for m in models)
        pane3 = ('<div class="tbl-wrap"><table class="tbl">%s</table></div>'
                 '<h3 style="margin:26px 0 12px;font-size:18px">%s 系列型号与额定电流</h3>'
                 '<div class="tbl-wrap"><table class="tbl"><thead><tr><th>型号</th><th>额定容量</th><th>额定输出电流（%s V）</th></tr></thead><tbody>%s</tbody></table></div>'
                 '<div class="note">%s</div>') % (rows if False else _spec_rows(c, s, False), e(s['code']), e(s['rated_v']), mrows, e(common.NOTE))
        tabs = ('<div class="tabs" id="tabs" data-tabs><div class="tab-hd" role="tablist"><button type="button" class="on" role="tab">产品描述</button>'
                '<button type="button" role="tab">卓越优势</button><button type="button" role="tab">技术参数</button></div>'
                '<div class="tab-pane on">%s</div><div class="tab-pane">%s</div><div class="tab-pane">%s</div></div>') % (pane1, pane2, pane3)
    body += tabs
    # prev next
    idx = [x['id'] for x in D.SERIES].index(s['id'])
    prev_s = D.SERIES[idx - 1] if idx > 0 else None
    next_s = D.SERIES[idx + 1] if idx < len(D.SERIES) - 1 else None
    pn = '<div class="pn">%s%s</div>' % (
        ('<a href="%s">%s：%s</a>' % (e(c.href('/products/%s.html' % prev_s['id'])), '上一页' if not en else 'Previous', e(prev_s['en_name'] if en else prev_s['name']))) if prev_s else '<span></span>',
        ('<a class="nx" href="%s">%s：%s</a>' % (e(c.href('/products/%s.html' % next_s['id'])), '下一页' if not en else 'Next', e(next_s['en_name'] if en else next_s['name']))) if next_s else '')
    body = body.replace('<section><div class="wrap"><div class="pd">', '<section style="padding-top:44px"><div class="wrap"><div class="pd">', 1)
    body += '<div class="wrap">' + pn + rel_cards(c, [x for x in series_pool(D, s['cat'], (s['id'],)) if x['id'] != s['id']][:4]) + '</div>' + cta_html(c) + '<div style="height:50px"></div>'
    ld_product = {
        '@context': 'https://schema.org', '@type': 'Product', 'name': name, 'sku': s['code'], 'mpn': s['code'],
        'description': desc, 'image': ['https://%s/assets/img/p/p%d.webp' % (S['domain'], p) for p in s['photos'][:4]],
        'brand': {'@type': 'Brand', 'name': 'NENGHUA'}, 'manufacturer': {'@type': 'Organization', 'name': COMPANY['name'] if not en else COMPANY['en']},
        'category': cname, 'url': c.abs(),
        'additionalProperty': [{'@type': 'PropertyValue', 'name': str(k), 'value': str(v)} for k, v in (s['en_specs'] if en else s['specs'])[:8]],
    }
    ld = [breadcrumb_jsonld(c, [('产品中心' if not en else 'Products', '/products/index.html'), (cname, '/products/cat-%s.html' % ct['id']), (name, '/products/%s.html' % s['id'])]), ld_product]
    return page_html(c, title, desc, kw, body, jsonld=ld, page_type='product', og_image='p/p%d.webp' % s['cover'])


def gen_model(c, s, m):
    D = c.D
    en = is_en(c)
    S = D.SITE
    c.path = 'products/%s.html' % m['slug']
    c.depth = 1 + (1 if en else 0)
    ct = cat_of(D, s['cat'])
    cname = ct['en'] if en else ct['name']
    name = s['en_name'] if en else s['name']
    models = series_models(s)
    mi = [x['id'] for x in models].index(m['id'])
    prev_m = models[mi - 1] if mi > 0 else None
    next_m = models[mi + 1] if mi < len(models) - 1 else None
    ph = ('three-phase' if s['phase'] == 3 else 'single-phase')
    title = ('%s %s_%s kVA %s型号参数 - 济南能华机电' % (m['id'], name, '%g' % m['cap'], S['cn'])) if not en else ('%s %s, %s, %s | NENGHUA POWER' % (m['id'], s['en_name'], fmt_cap(m['cap']), ph))
    desc = ('%s 是能华机电 %s 系列（%s）的 %s 机型，输出 %s V，额定输出电流约 %s A。%s' % (m['id'], name, s['code'], fmt_cap(m['cap']), s['rated_v'], m['cur'], s['short'])) if not en else \
        ('%s is the %s model of the NENGHUA %s series (%s): output %s V, rated output current about %s A (%s).' % (m['id'], fmt_cap(m['cap']), s['en_name'], s['code'], s['rated_v'], m['cur'], ph))
    kw = '%s,%s,%s,%s' % (m['id'], name, s['code'], ('%g kVA' % m['cap']))
    body = _banner(c, s['banner'], '%s %s' % (m['id'], name if not en else s['en_name']), S['en_name'], as_h1=False)
    body += crumb_html(c, [('产品中心' if not en else 'Products', '/products/index.html'), (cname, '/products/cat-%s.html' % ct['id']), (name, '/products/%s.html' % s['id']), (m['id'], None)])
    # 描述
    if en:
        p1 = ('%s is the %s model of the NENGHUA %s series (%s). It delivers %s at %s V, %s, rated output current about %s A. Typical configuration: %s.' % (
            m['id'], fmt_cap(m['cap']), s['en_name'], s['code'], fmt_cap(m['cap']), s['rated_v'], ph, m['cur'], s['en_short']))
        p2 = s['en_lead']
        p3 = (s['en_body'][0] if s.get('en_body') else '')
        sib = ''
        if prev_m or next_m:
            sib = 'Other capacities in the same series: ' + '; '.join('%s (%s)' % (x['id'], fmt_cap(x['cap'])) for x in models) + '.'
    else:
        p1 = ('%s 是能华机电 %s 系列（%s）中的 %s 机型，额定输出电压 %s V（%s），额定输出电流约 %s A；系列定位：%s。' % (
            m['id'], name, s['code'], fmt_cap(m['cap']), s['rated_v'], '三相' if s['phase'] == 3 else '单相', m['cur'], s['short']))
        p2 = s['lead']
        p3 = (s['body'][0] if s.get('body') else '')
        sib = ''
        if prev_m or next_m:
            parts = []
            if prev_m:
                parts.append('容量小一档的 %s（%s）' % (prev_m['id'], fmt_cap(prev_m['cap'])))
            if next_m:
                parts.append('容量大一档的 %s（%s）' % (next_m['id'], fmt_cap(next_m['cap'])))
            sib = '如果您所需的容量与 %s 不同，可对比同系列的%s；也可以把负载清单发给工程师重新核算。' % (m['id'], '、'.join(parts))
    spec_rows = [('型号' if not en else 'Model', m['id']), ('额定容量' if not en else 'Rated capacity', fmt_cap(m['cap'])),
                 ('额定输出电压' if not en else 'Rated output voltage', '%s V' % s['rated_v']),
                 ('额定输出电流' if not en else 'Rated output current', ('约 ' if not en else 'approx. ') + '%s A' % m['cur'])]
    base = s['en_specs'] if en else s['specs']
    for k, v in base:
        if k in ('额定容量', 'Capacity', '型号', 'Model'):
            continue
        spec_rows.append((k, v))
    rows = ''.join('<tr><th>%s</th><td>%s</td></tr>' % (e(k), e(v)) for k, v in spec_rows)
    mrows = ''.join('<tr><td><a href="%s">%s</a></td><td>%s</td><td>%s</td><td>%s</td><td>%s A</td></tr>' % (
        e(c.href('/products/%s.html' % x['slug'])), e(x['id']), e(fmt_cap(x['cap'])), e('%s V' % s['rated_v']), e('三相' if s['phase'] == 3 else '单相') if not en else e(ph + 'phase'),
        e(x['cur'])) for x in models) if not en else ''.join('<tr><td><a href="%s">%s</a></td><td>%s</td><td>%s</td><td>%s A</td></tr>' % (
            e(c.href('/products/%s.html' % x['slug'])), e(x['id']), e(fmt_cap(x['cap'])), e('%s V' % s['rated_v']), e(x['cur'])) for x in models)
    thead = ('<tr><th>型号</th><th>额定容量</th><th>输出电压</th><th>相数</th><th>额定输出电流</th></tr>' if not en else '<tr><th>Model</th><th>Capacity</th><th>Output voltage</th><th>Rated current</th></tr>')
    pane1 = '<p>%s</p><p>%s</p><p>%s</p><p>%s</p>' % (e(p1), e(p2), e(p3), e(sib))
    pane2 = '<div class="tbl-wrap"><table class="tbl">%s</table></div><div class="note">%s</div>' % (
        rows, e(common.NOTE) if not en else 'Note: typical values subject to the contract technical agreement. See the Chinese series page for the complete datasheet.')
    pane3 = ('<div class="tbl-wrap"><table class="tbl"><thead>%s</thead><tbody>%s</tbody></table></div>') % (thead, mrows)
    btns = '<a class="btn btn-blue" href="%s">%s</a><a class="btn btn-line" href="%s">%s</a>' % (
        e(c.href('/contact.html') + '?product=' + urllib.parse.quote(m['id'])), '咨询此型号' if not en else 'Enquire this model',
        e(c.href('/products/%s.html' % s['id'])), '返回系列页' if not en else 'Series page')
    body += ('<section style="padding-top:44px"><div class="wrap"><div class="pd">%s<div class="pd-info"><h1>%s</h1>'
             '<div class="sub">%s %s · %s · %s V · %s A</div>'
             '<div class="pd-meta"><div><b>%s：</b><a href="%s">%s</a>（<a href="%s">%s</a>）</div><div><b>%s：</b>%s</div><div><b>%s：</b>%s</div></div>'
             '<div class="pd-cta">%s</div></div></div>') % (
        _gallery(c, s, en), e('%s %s' % (m['id'], name if not en else s['en_name'])),
        e(fmt_cap(m['cap'])), e('三相' if (s['phase'] == 3 and not en) else ('单相' if not en else ph)), e(s['code']), e(s['rated_v']), e(m['cur']),
        '所属系列' if not en else 'Series', e(c.href('/products/%s.html' % s['id'])), e(name),
        e(c.href('/products/cat-%s.html' % ct['id'])), e(cname),
        '所属分类' if not en else 'Category', e(cname),
        '产品型号' if not en else 'Model', e(m['id']),
        btns)
    tabs = ('<div class="tabs" id="tabs" data-tabs><div class="tab-hd"><button type="button" class="on">%s</button><button type="button">%s</button><button type="button">%s</button></div>'
            '<div class="tab-pane on">%s</div><div class="tab-pane">%s</div><div class="tab-pane">%s</div></div>') % (
        '产品描述' if not en else 'Overview', '技术参数' if not en else 'Specifications', '同系列型号' if not en else 'Same series', pane1, pane2, pane3)
    body += tabs
    pn = '<div class="pn">%s%s</div>' % (
        ('<a href="%s">%s：%s %s</a>' % (e(c.href('/products/%s.html' % prev_m['slug'])), '上一页' if not en else 'Previous', e(prev_m['id']), e(fmt_cap(prev_m['cap'])))) if prev_m else '<span></span>',
        ('<a class="nx" href="%s">%s：%s %s</a>' % (e(c.href('/products/%s.html' % next_m['slug'])), '下一页' if not en else 'Next', e(next_m['id']), e(fmt_cap(next_m['cap'])))) if next_m else '')
    body += '<div class="wrap">' + pn + rel_cards(c, [x for x in series_pool(D, s['cat'], (s['id'],)) if x['id'] != s['id']][:4]) + '</div>' + cta_html(c) + '<div style="height:50px"></div>'
    ld_product = {
        '@context': 'https://schema.org', '@type': 'Product', 'name': '%s %s' % (m['id'], name), 'sku': m['id'], 'mpn': m['id'], 'model': m['id'],
        'description': desc, 'image': ['https://%s/assets/img/p/p%d.webp' % (S['domain'], s['cover'])],
        'brand': {'@type': 'Brand', 'name': 'NENGHUA'}, 'category': cname, 'url': c.abs(),
        'additionalProperty': [{'@type': 'PropertyValue', 'name': str(k), 'value': str(v)} for k, v in spec_rows],
    }
    ld = [breadcrumb_jsonld(c, [('产品中心' if not en else 'Products', '/products/index.html'), (cname, '/products/cat-%s.html' % ct['id']),
                                 (name, '/products/%s.html' % s['id']), (m['id'], '/products/%s.html' % m['slug'])]), ld_product]
    return page_html(c, title, desc, kw, body, jsonld=ld, page_type='product', og_image='p/p%d.webp' % s['cover'])