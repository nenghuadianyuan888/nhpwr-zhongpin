# -*- coding: utf-8 -*-
"""
济南能华机电 · 变频电源站群静态生成器
用法： python3 build.py            # 生成三站到 dist/
只改数据： data/*.py ；只改样式： static/style.css, static/main.js
"""
import os, sys, json, shutil, html, datetime, urllib.parse
from pathlib import Path

GEN = Path(__file__).resolve().parent
sys.path.insert(0, str(GEN / 'data'))
import common
from common import COMPANY
import bianpin, zhongpin, andian
import bianpin_solutions, bianpin_news, bianpin_faq_about
import bulk_news
from solutions_en import SOLUTIONS_EN

bianpin.SOLUTIONS = bianpin_solutions.SOLUTIONS
bianpin.NEWS = bianpin_news.NEWS
bianpin.NEWS_CATS = bianpin_news.NEWS_CATS
for _site in (bianpin, zhongpin, andian):
    for _sol in _site.SOLUTIONS:
        _ov = SOLUTIONS_EN.get(_site.SITE['sub'], {}).get(_sol['id'])
        if _ov:
            _sol.update(_ov)
bianpin.FAQS = bianpin_faq_about.FAQS
bianpin.ABOUT = bianpin_faq_about.ABOUT

SITES = [bianpin, zhongpin, andian]
DIST = GEN / 'dist'
TODAY = os.environ.get('BUILD_DATE') or datetime.date.today().isoformat()

FAQ_CAT_OVERRIDE = {
    'zhongpin': ['选型与参数', '应用与服务', '选型与参数', '选型与参数', '应用与服务', '选型与参数', '选型与参数', '选型与参数'],
    'andian': ['选型与参数', '应用与交付', '选型与参数', '选型与参数', '选型与参数', '选型与参数', '选型与参数', '应用与交付'],
}
CAT_BANNER = {
    'bianpin': {'single': 'single', 'three': 'three', 'high': 'high', 'rack': 'prog', 'mf': 'mf400', 'shore': 'shore'},
    'zhongpin': {'gd': 'mf400', 'gpu': 'mf400', 'rack': 'prog', 'mil': 'three'},
    'andian': {'lv': 'shore', 'box': 'shore', 'mob': 'high', 'ship': 'single'},
}
SUB_BANNER = {'products': 'products', 'solutions': 'solutions', 'news': 'news', 'about': 'about', 'contact': 'contact', 'faq': 'faq', 'model': 'model'}
NEWS_CAT_EN = {'技术文章': 'Technical', '选型指南': 'Selection Guide', '维护与故障': 'Maintenance & Troubleshooting', '行业资讯': 'Industry', '对比问答': 'Comparison & FAQ', '应用案例': 'Applications', '采购与报价': 'Procurement & Pricing', '公司新闻': 'Company'}
SUB_LABEL_EN = {'zhongpin': '400 Hz Medium Frequency Power', 'andian': 'Ship Shore Power', 'bianpin': 'Variable Frequency Power Supply'}
SITE_GROUP = [
    ('bianpin', '变频电源', 'Variable Frequency Power Supply', 'https://bianpin.nhpwr.com/'),
    ('zhongpin', '400Hz中频电源', '400 Hz Medium Frequency Power', 'https://zhongpin.nhpwr.com/'),
    ('andian', '船舶岸电电源', 'Ship Shore Power', 'https://andian.nhpwr.com/'),
]

ADV_DEFAULT = [
    ('factory', '源头厂家直供', '整机自产，机柜丝印 NENGHUA 能华机电'),
    ('rack', '按需定制', '容量、电压、频率、接口按工况定制'),
    ('cpu', '技术选型支持', '工程师按负载清单协助选型'),
    ('clock', '售后响应', '安装指导、调试培训、备件供应'),
    ('shield', '全球电网模拟', '110/120/220/230/240 V，50/60 Hz 预设'),
]
ADV = {
    'zhongpin': [
        ('mf', '400 Hz 输出', '115/200 V · 400 Hz 三相四线'),
        ('shield', '静变替代旋变', '效率 ≥ 92%，无旋转磨损'),
        ('rack', '柜式 / 机架 / 拖车', '按安装条件选择结构形式'),
        ('cpu', '按需定制', '容量、电压、接口按技术要求'),
        ('clock', '技术服务', '接线指导、调试与操作培训'),
    ],
    'andian': [
        ('mf', '50 → 60 Hz 变频', '港口市电转船舶制式'),
        ('shield', '船岸电气隔离', '隔离变压器输出'),
        ('rack', '30–1000 kVA', '柜式 / 集装箱 / 移动式 / 船用'),
        ('factory', '码头防腐防雨', '防盐雾涂装与户外密封'),
        ('clock', '技术服务', '泊位勘测、并船调试与培训'),
    ],
}

EN_FAQ = [
    ('What does NENGHUA POWER manufacture?', 'NENGHUA manufactures static variable frequency power supplies: single-phase and three-phase units, high power parallel cabinets, programmable and rack-mount AC sources, 400 Hz medium frequency static converters and ship shore power frequency converters, from 0.5 kVA to 2000 kVA.'),
    ('How do I choose a frequency converter capacity?', 'Add up the rated power (kW) of all loads that run at the same time, convert to kVA using a power factor of 0.8–0.9, then add a margin of 1.2 times. For motors with direct-on-line starting, allow 1.5–2 times the motor rating.'),
    ('Can the output voltage and frequency be customised?', 'Yes. Output voltage and frequency ranges, enclosures, interfaces and protection logic can be customised to the load and site conditions. Send the load list and we will propose a model.'),
    ('Do you supply documentation and spare parts?', 'Each unit is delivered with an operation manual, wiring diagram, factory test record and communication protocol where applicable. Spare parts and technical support are available through the contact details on this site.'),
    ('How do I request a quotation?', 'Send the product model, required capacity, input voltage, output range and site conditions through the contact page, e-mail 18766446695@163.com or call +86 531 6868 4888.'),
    ('Where can I find Chinese technical details?', 'The Chinese site carries full series data sheets, model lists and application notes. Use the 中文 switch in the header to open the corresponding Chinese page.'),
]


NEWS_EN = {
    'zhongpin': {
        'why-115-200v-400hz': ('Why 400 Hz Power Is 115/200 V: The Origin of Aircraft Power Standards',
            'Aircraft use 400 Hz to shrink transformers and motors; 115 V phase / 200 V line is the international three-phase four-wire aircraft standard.'),
        'static-vs-motor-generator': ('400 Hz Static Converter vs Motor-Generator Set: Efficiency, Noise and Maintenance',
            'Motor-generator sets generate 400 Hz by rotation; static converters use IGBT inversion — higher efficiency, lower noise, tighter frequency and less maintenance.'),
        'gpu-capacity-selection': ('How to Size an Aviation Ground Power Unit',
            '30–60 kVA covers most pre/post-flight checks; 90–180 kVA suits full-aircraft energisation. Add up simultaneous loads and allow 1.2x margin.'),
        'avionics-rack-400hz': ('Rack-mount 400 Hz Power Supplies in Avionics Test Benches',
            '19-inch avionics racks use 1–10 kVA, 2U–4U 400 Hz supplies in parallel for independent feeds to multiple units under test.'),
        '400hz-stability-test': ('Voltage and Frequency Stability of 400 Hz Supplies and Its Effect on Avionics Testing',
            'Airborne equipment is designed for 115/200 V, 400 Hz. Supply voltage and frequency errors directly affect test repeatability.'),
        'nenghua-400hz-delivery': ('NENGHUA 400 Hz Static Power Supplies: Cabinet, Rack-mount and Trailer Versions',
            'Cabinet, rack-mount and trailer 400 Hz units serve hangars, avionics benches and the apron; confirm output standard, capacity, interfaces and accessories before ordering.'),
    },
    'andian': {
        'what-is-shore-power': ('What Is Shore Power? System Components Explained',
            'A shore power system comprises shore-side supply, ship-to-shore connection, ship receiving equipment and metering; the converter adapts port mains to the ship standard.'),
        'how-50hz-feeds-60hz-ship': ('How 50 Hz Port Mains Supply a 60 Hz Ship: Shore Power Converter Working Principle',
            'Rectifier, DC bus, IGBT inverter and isolation transformer convert 50 Hz port power into 60 Hz ship power at 400/440 V.'),
        'shore-capacity-selection': ('How to Size a Shore Power Converter by Auxiliary Load',
            'Size from the ship auxiliary load and the number of berths: 30–160 kVA for inland vessels, 200–500 kVA for larger ships, up to 1000 kVA for centralised supply.'),
        'lv-vs-hv-shore': ('Low Voltage vs High Voltage Shore Power and the Retrofit Path for Small Ports',
            'Low voltage shore power suits small and medium vessels; high voltage suits large ships. Inland and coastal berths can start with cabinet, containerised or mobile low voltage units.'),
        'container-shore-deploy': ('Deploying Containerised Shore Power in Port Retrofits',
            'A container integrates converter, distribution, metering, ventilation and fire protection. Check foundation, lifting access, cable routes and corrosion protection before installation.'),
        'nenghua-shore-delivery': ('NENGHUA Shore Power Delivery: From Berth Survey to Ship Connection',
            'Delivery covers berth survey, configuration and interface confirmation, production, on-site installation and commissioning with the ship.'),
    },
}
for _D in SITES:
    _m = NEWS_EN.get(_D.SITE['sub'], {})
    for _n in _D.NEWS:
        _n.setdefault('en_title', _m.get(_n['id'], (_n['title'], ''))[0])
        _n.setdefault('en_summary', _m.get(_n['id'], (_n['title'], ''))[1])
    bulk_news.attach(_D)

# --------------------------------------------------------------------------------------
# Icons
# --------------------------------------------------------------------------------------
ICONS = {
    'single': '<rect x="10" y="8" width="28" height="32" rx="4"/><circle cx="17" cy="17" r="2"/><circle cx="24" cy="17" r="2"/><circle cx="31" cy="17" r="2"/><path d="M17 25h14M17 31h9"/>',
    'three': '<circle cx="24" cy="12" r="4.5"/><circle cx="12" cy="34" r="4.5"/><circle cx="36" cy="34" r="4.5"/><path d="M22 16 14 30M26 16l8 14M16.5 34h15"/>',
    'high': '<rect x="12" y="6" width="24" height="36" rx="3"/><path d="M25 13 17 26h6l-1 9 9-13h-6l0-9Z"/><path d="M16 37h4M28 37h4"/>',
    'mf': '<path d="M5 23c4.5-11 8-11 12.5 0s8 11 12.5 0 8-11 12.5 0"/><path d="M8 37h26"/><path d="M37 13l4 4-4 4"/>',
    'rack': '<rect x="8" y="8" width="32" height="8" rx="2"/><rect x="8" y="20" width="32" height="8" rx="2"/><rect x="8" y="32" width="32" height="8" rx="2"/><path d="M13 12h2M13 24h2M13 36h2"/><circle cx="33" cy="12" r="1"/><circle cx="33" cy="24" r="1"/><circle cx="33" cy="36" r="1"/>',
    'plane': '<path d="M24 5c1.6 0 2.6 1.6 2.6 3.5V19l15 9v3.5l-15-4.5v8l4.5 3.5v3L24 41l-7.1 2.5v-3L21.4 37v-8L6.4 33.5V30l15-9V8.5C21.4 6.6 22.4 5 24 5Z"/>',
    'shield': '<path d="M24 5 8 11v11c0 9.5 6.8 16.6 16 21 9.2-4.4 16-11.5 16-21V11L24 5Z"/><path d="M16.5 24l5.5 5.5L32 19"/>',
    'ship': '<path d="M6 30h36l-4 9H10l-4-9Z"/><path d="M12 30V18h24v12"/><path d="M24 18v-8M20 10h8"/><path d="M4 43c3 0 3-2 6-2s3 2 6 2 3-2 6-2 3 2 6 2 3-2 6-2 3 2 6 2"/>',
    'box': '<path d="M6 16 24 7l18 9v18l-18 9-18-9V16Z"/><path d="M6 16l18 9 18-9M24 25v18"/>',
    'truck': '<path d="M4 12h24v20H4z"/><path d="M28 18h9l6 7v7H28"/><circle cx="12" cy="36" r="4"/><circle cx="35" cy="36" r="4"/>',
    'motor': '<circle cx="22" cy="24" r="14"/><path d="M16 30V18l6 7 6-7v12"/><path d="M36 24h8M40 20v8"/>',
    'plug': '<path d="M18 6v9M30 6v9"/><path d="M12 15h24v6a12 12 0 0 1-24 0v-6Z"/><path d="M24 33v9"/>',
    'solar': '<circle cx="24" cy="15" r="6"/><path d="M24 3v3M24 24v3M11 15h3M34 15h3M15 6l2 2M33 6l-2 2"/><path d="M10 42l6-11h22l-6 11H10Z"/><path d="M17 31l2 11M24 31l1 11M31 31l-2 11"/>',
    'flask': '<path d="M19 6h10M21 6v12L11 38a3 3 0 0 0 2.7 4.3h20.6A3 3 0 0 0 37 38L27 18V6"/><path d="M16 30h16"/>',
    'heart': '<path d="M24 41S7 31 7 19a9 9 0 0 1 17-4 9 9 0 0 1 17 4c0 12-17 22-17 22Z"/><path d="M13 24h6l3-6 4 11 3-5h6"/>',
    'factory': '<path d="M6 42V20l10 7v-7l10 7V10h14v32H6Z"/><path d="M12 34h4M22 34h4M32 34h6"/>',
    'cpu': '<rect x="13" y="13" width="22" height="22" rx="3"/><rect x="19" y="19" width="10" height="10" rx="1"/><path d="M18 6v7M24 6v7M30 6v7M18 35v7M24 35v7M30 35v7M6 18h7M6 24h7M6 30h7M35 18h7M35 24h7M35 30h7"/>',
    'anchor': '<circle cx="24" cy="9" r="4"/><path d="M24 13v29"/><path d="M15 22h18"/><path d="M7 28c1 11 8 16 17 16s16-5 17-16"/><path d="M7 28l-3 4M7 28l4 3M41 28l3 4M41 28l-4 3"/>',
}
U = {
    'down': '<path d="M6 9l6 6 6-6"/>',
    'left': '<path d="M15 5l-7 7 7 7"/>',
    'right': '<path d="M9 5l7 7-7 7"/>',
    'home': '<path d="M3 11l9-8 9 8"/><path d="M5 10v10h14V10"/>',
    'phone': '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2Z"/>',
    'chat': '<path d="M21 12a8 8 0 0 1-8 8H4l2-4a8 8 0 1 1 15-4Z"/><path d="M8 12h.01M12 12h.01M16 12h.01"/>',
    'mail': '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',
    'pin': '<path d="M12 21s7-6.2 7-12a7 7 0 1 0-14 0c0 5.8 7 12 7 12Z"/><circle cx="12" cy="9" r="2.5"/>',
    'clock': '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    'send': '<path d="M21 3 3 10l7 3 3 7 8-17Z"/><path d="M10 13l4-4"/>',
    'zoom': '<circle cx="11" cy="11" r="7"/><path d="M20 20l-3.5-3.5"/><path d="M8 11h6M11 8v6"/>',
}


def icon(name, cls=''):
    return ('<svg class="%s" viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="1.7" '
            'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">%s</svg>' % (cls, ICONS.get(name, ICONS['cpu'])))


def ui(name, cls=''):
    return ('<svg class="%s" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" '
            'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">%s</svg>' % (cls, U[name]))


def e(s):
    return html.escape(str(s), quote=True)


# --------------------------------------------------------------------------------------
# Context
# --------------------------------------------------------------------------------------
def _clean(target):
    """规范化站内目标：去前导 /，去重复的 en/ 前缀，目录补 index.html，栏目别名补 .html。"""
    t = str(target).lstrip('/')
    if t.startswith('en/'):
        t = t[3:]
    if t in ('contact/', 'faq/', 'about/'):
        t = t[:-1] + '.html'
    if t.endswith('/'):
        t += 'index.html'
    return t


def final_rel(t):
    """把文件路径转为 Cloudflare Pages 最终 URL 相对路径：去掉 .html，index.html 变尾斜杠。"""
    t = str(t).lstrip('/')
    if t.startswith('en/'):
        t = t[3:]
    if t == 'index.html':
        return ''
    if t.endswith('/index.html'):
        return t[:-len('index.html')]
    if t.endswith('.html'):
        return t[:-5]
    return t


class Ctx:
    def __init__(self, D, lang, path, page=''):
        self.D = D
        self.lang = lang
        self.path = path            # zh 根相对路径，如 products/sp-prog.html
        self.page = page            # 栏目 key，用于导航高亮
        self.depth = path.count('/') + (1 if lang == 'en' else 0)

    @property
    def pre(self):
        return '../' * self.depth

    @property
    def hub(self):
        return 'hub' if False else self.D.SITE['sub']

    def href(self, target, lang=None):
        """站内相对链接：默认当前语言；始终指向最终（无 .html、目录尾斜杠）URL，避免 308 跳转。"""
        use = self.lang if lang is None else lang
        t = final_rel(_clean(target))
        if use == 'en':
            t = 'en/' + t
        if not t:
            return self.pre or './'
        return self.pre + t

    def href_lang(self, target, lang):
        return self.href(target, lang=lang)

    def abs(self, target=None, en=None):
        t = final_rel(_clean(target if target is not None else self.path))
        use_en = (self.lang == 'en') if en is None else en
        if use_en:
            t = 'en/' + t
        return 'https://' + self.D.SITE['domain'] + '/' + t

    def asset(self, rel):
        return self.pre + 'assets/' + rel.lstrip('/')

    def img(self, rel):
        return self.pre + 'assets/img/' + rel.lstrip('/')

    def qr_wechat(self):
        return self.pre + 'assets/img/qr-wechat.png'

    def qr_site(self):
        return self.pre + 'assets/img/qr-site.png'

    def is_en(self):
        return self.lang == 'en'


def is_en(c):
    return c.lang == 'en'


# --------------------------------------------------------------------------------------
# Models
# --------------------------------------------------------------------------------------
def model_id(code, cap):
    return '%s-%d' % (code, int(round(cap * 1000)))


def model_slug(code, cap):
    return model_id(code, cap).lower()


def model_current(cap, rated_v, phase):
    i = cap * 1000.0 / (rated_v * (1.732 if phase == 3 else 1.0))
    return round(i, 1)


def fmt_cap(cap):
    return ('%g' % cap) + ' kVA'


def series_models(s):
    out = []
    for cap in s['caps']:
        out.append(dict(id=model_id(s['code'], cap), slug=model_slug(s['code'], cap), cap=cap,
                        cur=model_current(cap, s['rated_v'], s['phase'])))
    return out



EN = {
 'sp-prog': ('0.5–30 kVA · single-in single-out · 0–300 V · 45–400 Hz', [
   ('One-touch grid presets', 'Built-in presets for 110 V/60 Hz, 120 V/60 Hz, 220 V/50 Hz, 230 V/50 Hz, 100 V/50 Hz and 100 V/60 Hz, switchable on the touch screen.'),
   ('Isolated, pure sine output', 'Output isolation transformer; THD ≤ 2% at full load; acts as a clean test power source.'),
   ('Programmable ramp', '0–300 V and 45–400 Hz continuously adjustable with 10 sets of voltage/frequency steps and ramp/hold modes.'),
   ('DSP control', '7-inch touch screen shows voltage, current, frequency, power and PF.'),
   ('Communication', 'RS485 (Modbus-RTU) standard; RS232 and LAN optional.'),
   ('Protection', 'Over-voltage, over-current, over-temperature, short circuit and input under-voltage; outputs trip and report codes on fault.')]),
 'sp-std': ('0.5–10 kVA · rotary knob / keypad · 0–300 V · 45–400 Hz', [
   ('Rotary knob and keypad', 'Simple panel operation for daily voltage and frequency setting.'),
   ('Stable sine output', 'Isolated output, THD ≤ 2%; suitable for R&D, inspection and repair benches.'),
   ('Preset grid voltages', 'Quick keys for common 50 Hz and 60 Hz grid standards.'),
   ('Compact 0.5–10 kVA', 'Bench-top or floor-standing, single-phase 220 V input.')]),
 'tp-std': ('3–300 kVA · three-phase four-wire · 0–520 V · 45–400 Hz', [
   ('Three-phase four-wire', '0–520 V line voltage, 45–400 Hz continuously adjustable.'),
   ('High power density', 'From 3 kVA bench units to 300 kVA cabinets with forced air cooling.'),
   ('DSP sine synthesis', 'SPWM IGBT inverter with output isolation transformer; THD ≤ 2% (linear load).'),
   ('Touch screen', 'Shows phase voltages, currents, frequency, power and PF; sets protection limits.'),
   ('Modular power units', 'Higher capacities use modular power units for easier service.'),
   ('Protection and alarms', 'Over-voltage, over-current, over-temperature, short circuit, phase loss and input under-voltage.')]),
 'tp-prog': ('3–500 kVA · 45–500 Hz · programmable steps · RS485/LAN', [
   ('Programmable sequences', 'Up to 10 sets of voltage/frequency/time steps with ramp and hold for grid simulation.'),
   ('Wide frequency range', '45–500 Hz; voltage 0–520 V continuously adjustable.'),
   ('Grid simulation', 'Reproduce voltage dips, frequency drift and 50/60 Hz changeover for export appliance and PV inverter testing.'),
   ('Remote control', 'RS485 standard, LAN optional, for test software integration.'),
   ('500 kVA capability', 'Modular parallel cabinets for high power test lines.'),
   ('Isolated output', 'Output transformer separates the equipment under test from the mains.')]),
 'hp-cab': ('100–2000 kVA · cabinet · 0–690 V · 45–400 Hz · air/water cooling', [
   ('Up to 2000 kVA', 'Multi-cabinet parallel output for large motor, transformer and production-line testing.'),
   ('0–690 V output', 'Wide voltage range for industrial, marine and export equipment.'),
   ('Air or water cooling', 'Forced air standard; water cooling option for high ambient temperature or low noise.'),
   ('IGBT platform', 'IGBT inverter with isolation transformer; efficiency ≥ 93%.'),
   ('Redundancy options', 'N+1 module redundancy available for critical production lines.'),
   ('Remote monitoring', 'Optional touch screen and Ethernet monitoring of each cabinet.')]),
 'hp-mod': ('200–1000 kVA · N+1 redundant · 100 kVA per module · online expansion', [
   ('Modular 100 kVA units', 'Add or replace modules without stopping the whole system.'),
   ('N+1 redundancy', 'One spare module keeps the system running if another fails.'),
   ('Online expansion', 'Expand capacity as production grows.'),
   ('Hot-swap maintenance', 'A faulty module can be isolated and replaced quickly.'),
   ('Shared control', 'Master controller balances modules and shows per-module status.'),
   ('Efficiency ≥ 93%', 'IGBT inverter with isolation output transformer.')]),
 'prog-rack': ('1–15 kVA · 19-inch 2U/3U/4U · 0–300 V · 45–400 Hz', [
   ('19-inch rack mount', '2U/3U/4U chassis for test racks and system integration.'),
   ('Programmable output', '0–300 V, 45–400 Hz, ramp and step sequences for automated test.'),
   ('Remote interfaces', 'RS485 standard, RS232/LAN optional; suited to ATE systems.'),
   ('Low THD', 'Pure sine output with isolation transformer.'),
   ('Quiet forced air cooling', 'Front-to-back airflow for multi-unit racks.')]),
 'mf-400': ('1–300 kVA · 115/200 V 400 Hz · three-phase four-wire · aviation ground power', [
   ('400 Hz aviation standard', '115 V phase / 200 V line, three-phase four-wire output.'),
   ('Static replacement for M-G sets', 'No rotating parts; efficiency ≥ 92%; low noise and maintenance.'),
   ('Fast load transient response', 'Digital closed-loop control recovers voltage quickly on load steps.'),
   ('Isolated output', 'Output isolation transformer for airborne and precision equipment.'),
   ('Touch screen monitoring', 'Three-phase voltage, current, frequency and power on one screen.'),
   ('Parallel cabinets', '180–300 kVA by parallel cabinets.')]),
 'shore': ('30–500 kVA · 50/60 Hz conversion · 400/440 V · port & shipyard', [
   ('50 Hz to 60 Hz conversion', 'Converts port mains to the 60 Hz ship standard (or 380 V/50 Hz).'),
   ('Ship-to-shore isolation', 'Output isolation transformer separates ship and port earth systems.'),
   ('Soft start', 'Voltage and frequency ramp up to avoid shock to the ship grid.'),
   ('Full protection', 'Over-current, over/under-voltage, over-temperature, short circuit and earth fault.'),
   ('Anti-corrosion options', 'Coatings and rain protection for port environments.'),
   ('Shore accessories', 'Ship-to-shore plugs, cable reels and metering optional.')]),
 'mf-gd': ('5–300 kVA · 115/200 V 400 Hz · three-phase four-wire · floor cabinet', [
   ('Static replacement for M-G sets', 'No rotating parts, efficiency ≥ 92%, low noise, low maintenance.'),
   ('115/200 V · 400 Hz', 'Three-phase four-wire output, frequency stability ≤ 0.01%.'),
   ('Fast transient recovery', 'Digital closed-loop control recovers voltage quickly on load steps.'),
   ('Isolated output', 'Output isolation transformer for airborne and precision electronics.'),
   ('Touch screen monitoring', 'Three-phase voltage, current, frequency and power on one screen.'),
   ('Parallel cabinets', '180–300 kVA by parallel cabinets.')]),
 'mf-gpu': ('10–120 kVA · trailer / mobile · 115/200 V 400 Hz · apron support', [
   ('Trailer chassis', 'Four-wheel trailer with tow bar and parking brake for movement between stands.'),
   ('Rain cover', 'Protection for outdoor parking and light rain operation.'),
   ('Aircraft plug and cable reel', 'Output cable reel and plug selected to match the aircraft interface.'),
   ('Emergency stop', 'Panel and remote emergency stop buttons.'),
   ('Cold climate option', 'Cabinet heater and dehumidifier for cold airfields.')]),
 'mf-rack': ('1–10 kVA · 19-inch 2U/3U/4U · 115/200 V 400 Hz', [
   ('19-inch rack mount', '2U / 3U / 4U chassis for standard avionics racks.'),
   ('115/200 V · 400 Hz', 'Three-phase four-wire output with voltage trim.'),
   ('Remote control', 'RS485 standard; RS232 / LAN optional.'),
   ('Multi-unit racks', 'Front-to-back airflow avoids heat build-up in stacked racks.')]),
 'mf-mil': ('30–180 kVA · multi-channel output · test stations & field supply · custom', [
   ('Multi-channel outputs', '2–4 independent 400 Hz outputs per cabinet, each with own settings and protection.'),
   ('Remote monitoring', 'Voltage, current, power and alarms reported to the monitoring console.'),
   ('Environmental options', 'Dust/moisture protection, heater, vibration hardening.'),
   ('Custom configuration', 'Capacity, channel count, interfaces and enclosure to specification.')]),
 'shore-lv': ('30–315 kVA · integrated cabinet · 380 V/50 Hz → 440 V/60 Hz', [
   ('50 Hz → 60 Hz conversion', 'Port mains converted to ship standard with adjustable output voltage.'),
   ('Ship-to-shore isolation', 'Output isolation transformer separates hull from port grid.'),
   ('Soft start', 'Controlled voltage and frequency ramp reduces impact on the ship grid.'),
   ('Full protection', 'Over-current, over/under-voltage, over-temperature, short circuit and earth fault.'),
   ('Anti-corrosion cabinet', 'Optional marine coating for salt-laden port air.'),
   ('Shore accessories', 'Plugs, cable reels and meters optional.')]),
 'shore-box': ('200–1000 kVA · containerised · retrofit & new berths', [
   ('Container integrated', 'Converter, distribution, metering, ventilation and fire protection in one enclosure.'),
   ('200–1000 kVA', 'Parallel cabinets or high power cabinet to suit the berth.'),
   ('Fast deployment', 'Wired and tested before delivery; short on-site work.'),
   ('Corrosion and rain protection', 'Outdoor coating and sealing for quay environments.'),
   ('Metering and monitoring', 'Billing meters and remote monitoring optional.')]),
 'shore-mob': ('50–250 kVA · skid / trailer · temporary and mobile supply', [
   ('Mobile', 'Skid or trailer mounted for flexible positioning in the port.'),
   ('Temporary supply', 'Temporary berthing, repairs and emergency supply.'),
   ('Plug and play', 'Cable reel and ship-to-shore connection device available.'),
   ('50–250 kVA', 'Single or twin enclosure combinations.')]),
 'shore-ship': ('30–200 kVA · 50/60 Hz selectable · on-board and trials', [
   ('50/60 Hz selectable', 'Output frequency set to the vessel standard.'),
   ('Adjustable voltage', 'Set within 400/440 V as required.'),
   ('Marine customisation', 'Enclosure size, cable direction, moisture and salt-spray protection optional.'),
   ('Isolated output', 'Isolation transformer protects the ship grid.')]),
}
for _D in SITES:
    for _s in _D.SERIES:
        _sh, _fs = EN.get(_s['id'], ('', []))
        _s['en_short'] = _sh
        _s['en_features'] = _fs

for _D in SITES:
    _D.MODELS_BY_ID = {}
    for _s in _D.SERIES:
        for _m in series_models(_s):
            _D.MODELS_BY_ID[_m['id'].lower()] = (_m, _s)


def find_model(D, slug):
    return D.MODELS_BY_ID.get(slug.lower())


def series_short(s):
    return s.get('short', '')


def cat_of(D, cid):
    for c in D.CATS:
        if c['id'] == cid:
            return c
    return None


def sol_of(D, sid):
    for s in D.SOLUTIONS:
        if s['id'] == sid:
            return s
    return None


def faq_list(D):
    out = []
    ov = FAQ_CAT_OVERRIDE.get(D.SITE['sub'])
    for i, f in enumerate(D.FAQS):
        if len(f) == 3:
            out.append((f[0], f[1], f[2]))
        else:
            out.append(((ov[i] if ov else '常见问题'), f[0], f[1]))
    return out


def faq_cats(D):
    seen = []
    for c, q, a in faq_list(D):
        if c not in seen:
            seen.append(c)
    return seen


def news_cats(D):
    return getattr(D, 'NEWS_CATS', None) or ['全部', '技术文章', '行业资讯', '公司新闻']


def banner_name(D, name):
    sub = D.SITE['sub']
    if sub != 'bianpin':
        cand = name + '.jpg'
        if not (GEN / 'assets/img/b' / cand).exists():
            # 子站缺省回退
            prefix = 'z_' if sub == 'zhongpin' else 'a_'
            if (GEN / 'assets/img/b' / (prefix + name + '.jpg')).exists():
                return prefix + name
            if name in SUB_BANNER:
                return prefix + SUB_BANNER[name]
            return prefix + 'products'
    return name