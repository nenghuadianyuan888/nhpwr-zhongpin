# -*- coding: utf-8 -*-
"""
变频电源三站 · 批量新闻文章生成引擎
------------------------------------------------------------------
输入：../新闻标题/rows_{sub}.json （含 title / cat / lt / kw / slots）
输出：news_bulk/{sub}.json       （每条含 id / cat / date / title / summary / body / bulk）
内容依据：站点真实系列参数、解决方案、FAQ 与通用电气工程知识；
         不编造客户名称、业绩数字与无法核实的统计数据。
内容规则参考：
  - claude-seo / seo-content：E-E-A-T、首段给结论、H1→H2→H3、表格/列表、FAQ、内链
  - claude-seo / seo-geo：answer-first、自包含结论块、问句小标题、参数表、可引用定义
  - article-writing（GitHub）：先讲具体结论再解释、每节只做一件事、不虚构案例与证据
"""
import json, math, random, re, sys, zlib
from pathlib import Path

HERE = Path(__file__).resolve().parent
NEWS_DIR = HERE.parent / '新闻标题'
sys.path.insert(0, str(HERE / 'data'))
import common  # noqa
import bianpin, zhongpin, andian, bianpin_solutions, bianpin_faq_about  # noqa

bianpin.SOLUTIONS = bianpin_solutions.SOLUTIONS
bianpin.FAQS = bianpin_faq_about.FAQS

DATE = '2026-12-27'
CAT_SLUG = {
    '技术文章': 'tech', '选型指南': 'select', '维护与故障': 'maint', '行业资讯': 'industry',
    '对比问答': 'compare', '应用案例': 'case', '采购与报价': 'buy', '公司新闻': 'company',
}
ALL_CATS = ['技术文章', '选型指南', '维护与故障', '行业资讯', '对比问答', '应用案例', '采购与报价', '公司新闻']

# ---------------------------------------------------------------------------
# 站点知识
# ---------------------------------------------------------------------------
SERIES_ALIAS = {
    'bianpin': {
        '单相变频电源': 'sp-std', '单相可编程变频电源': 'sp-prog', '单相智能变频电源': 'sp-std',
        '三相变频电源': 'tp-std', '三相可编程变频电源': 'tp-prog', '三相智能变频电源': 'tp-std',
        '大功率变频电源': 'hp-cab', '大功率柜式变频电源': 'hp-cab', '柜式变频电源': 'hp-cab',
        '模块化变频电源': 'hp-mod', '模块化并联变频电源': 'hp-mod',
        '机架式变频电源': 'prog-rack', '可编程变频电源': 'tp-prog', '程控变频电源': 'tp-prog',
        '智能变频电源': 'sp-std', '数字式变频电源': 'tp-std', '交流稳压变频电源': 'tp-std',
        '400Hz中频静变电源': 'mf-400', '船舶岸电变频电源': 'shore', '变频电源': 'tp-std',
        '交流变频电源': 'tp-std', '变频变压电源': 'tp-std', '稳压稳频电源': 'tp-std',
    },
    'zhongpin': {
        '400Hz中频电源': 'mf-gd', '400Hz中频静变电源': 'mf-gd', '中频电源': 'mf-gd',
        '400Hz静变电源': 'mf-gd', '中频静变电源': 'mf-gd', '400Hz变频电源': 'mf-gd',
        '400Hz中频静变电源': 'mf-gd', '400Hz中频电源柜': 'mf-gd', '柜式400Hz电源': 'mf-gd',
        '400Hz稳频电源': 'mf-gd', '400Hz逆变电源': 'mf-gd', '400Hz电源': 'mf-gd',
        '航空地面电源': 'mf-gpu', '航空静变电源': 'mf-gpu', '航空地面静变电源': 'mf-gpu',
        '航空地面电源装置': 'mf-gpu', '移动式航空地面电源': 'mf-gpu', '拖车式400Hz电源': 'mf-gpu',
        '机架式400Hz电源': 'mf-rack', '19英寸机架式400Hz电源': 'mf-rack', '400Hz程控电源': 'mf-rack',
        '军工中频电源柜': 'mf-mil', '军工400Hz电源': 'mf-mil', '军用400Hz电源': 'mf-mil',
    },
    'andian': {
        '岸电电源': 'shore-lv', '船舶岸电': 'shore-lv', '岸电变频电源': 'shore-lv', '港口岸电': 'shore-lv',
        '低压岸电': 'shore-lv', '低压岸电变频电源': 'shore-lv', '低压岸电系统': 'shore-lv',
        '岸电系统': 'shore-lv', '船舶岸电电源': 'shore-lv', '船舶岸电系统': 'shore-lv',
        '岸电变频装置': 'shore-lv', '岸电变频电源柜': 'shore-lv', '船舶岸电变频柜': 'shore-lv',
        '岸电电源柜': 'shore-lv', '固定式岸电电源': 'shore-lv', '码头岸电箱': 'shore-lv',
        '岸电接电箱': 'shore-lv', '岸电插座箱': 'shore-lv', '船用岸电箱': 'shore-ship',
        '船舶受电装置': 'shore-ship', '岸电电缆卷筒': 'shore-mob',
        '集装箱式岸电电源': 'shore-box', '集装箱岸电': 'shore-box',
        '移动式岸电电源': 'shore-mob', '船用变频电源': 'shore-ship',
    },
}

# 场景到解决方案的匹配关键词
SOLUTION_HINTS = {
    'bianpin': [
        ('export-test', ['出口', '家电', '小家电', '进口', '全球电网', '电压频率']),
        ('motor-test', ['电机', '变压器', '电抗器', '压缩机', '水泵', '风机']),
        ('aerospace-400hz', ['航空', '航天', '军工', '400Hz', '机载', '雷达']),
        ('shore-power', ['岸电', '船舶', '船用', '港口']),
        ('pv-storage-test', ['光伏', '储能', '逆变器', '并网', '充电桩']),
        ('lab-test', ['实验室', '检测', '计量', '质检', '高校', '科研', '认证']),
        ('medical-it', ['医疗', '精密', '仪器', '服务器', 'IT', '通讯设备']),
        ('production-line', ['产线', '老化', '下线', '来料', '抽检', '生产']),
    ],
    'zhongpin': [
        ('aviation-ground', ['机库', '停机坪', '航线', '机场', '航前', '航后', '地面通电', '保障', '试飞']),
        ('avionics-test', ['航电', '机载', '仪表', '航空电子', '测试台', '附件', '维修', 'MRO']),
        ('defence-radar', ['军工', '雷达', '通信', '阵地', '试验站', '方舱', '研究所']),
        ('naval-marine', ['舰船', '船厂', '系泊', '码头']),
    ],
    'andian': [
        ('port-quay', ['码头', '港口', '泊位', '客运', '邮轮', '集装箱', '滚装']),
        ('shipyard', ['船厂', '修船', '造船', '船舶修理', '舾装', '坞内']),
        ('inland-water', ['内河', '客渡', '航道', '水上服务区', '渔港', '长江']),
        ('ship-test', ['系泊', '试验', '调试', '试航', '船用']),
    ],
}

D_MODS = {'bianpin': bianpin, 'zhongpin': zhongpin, 'andian': andian}


def norm_faqs(D):
    out = []
    for f in getattr(D, 'FAQS', []):
        if len(f) == 3:
            out.append((f[1], f[2]))
        elif len(f) == 2:
            out.append((f[0], f[1]))
    return out


class KB:
    def __init__(self, sub):
        self.sub = sub
        self.D = D_MODS[sub]
        self.site = self.D.SITE
        self.series_list = self.D.SERIES
        self.series = {s['id']: s for s in self.D.SERIES}
        self.solutions = {s['id']: s for s in self.D.SOLUTIONS}
        self.solution_list = self.D.SOLUTIONS
        self.faqs = norm_faqs(self.D)


KBS = {k: KB(k) for k in ('bianpin', 'zhongpin', 'andian')}


# ---------------------------------------------------------------------------
# 基础工具
# ---------------------------------------------------------------------------
def pickv(rng, *variants):
    """从多套等义表述中按文章随机选一套，用于固定段落的块级降重。"""
    return variants[rng.randrange(len(variants))]


def pick(rng, *opts):
    return opts[rng.randrange(len(opts))]


def sv(s, key, default=''):
    for k, v in s['specs']:
        if k == key:
            return v
    for k, v in s['specs']:
        if key in k:
            return v
    return default


def spec_rows(s, keys=None, n=7):
    sd = dict(s['specs'])
    keys = keys or ['额定容量', '输入电源', '输出电压', '输出频率', '电压稳定度', '波形失真度', '效率', '结构形式', '防护等级']
    out = []
    for key in keys:
        if len(out) >= n:
            break
        if key in sd:
            out.append([key, sd[key]])
        else:
            cand = next((k for k in sd if key in k), None)
            if cand and [cand, sd[cand]] not in out:
                out.append([cand, sd[cand]])
    return out


def table(rows, head=None):
    if head is not None:
        return [head] + rows
    return rows


def model_of(ser, cap):
    return '%s-%d' % (ser['code'], int(round(cap * 1000)))


def cap_example(ser, rng=None):
    caps = ser.get('caps') or [10]
    if rng is not None and len(caps) > 1:
        # 在中间档位中随文章变化，避免每篇算例都是同一容量
        lo = max(0, len(caps) // 4)
        hi = max(lo + 1, len(caps) - len(caps) // 4)
        return rng.choice(caps[lo:hi])
    # 取中间偏上的常见档位，让算例有代入感
    return caps[min(len(caps) - 1, max(0, len(caps) // 2))]


CALC_AMP = [(4, 32), (6, 42), (10, 58), (16, 78), (25, 105), (35, 130), (50, 160),
            (70, 200), (95, 240), (120, 285), (150, 325), (185, 375), (240, 440)]


def calc_blocks(K, ser, row, rng):
    """本工况配套核算：由系列额定电压/容量反推电流、电缆、压降、线损与年电量，逐篇数值不同且物理自洽。"""
    rated_v = float(ser.get('rated_v') or 380)
    phase = int(ser.get('phase') or 3)
    fac = 1.732 if phase == 3 else 1.0
    # 选一个额定电流不超过 400 A 的档位，避免示例过于极端；无合适档位时取最小容量
    caps = ser.get('caps') or [10]
    ok = [c for c in caps if (c * 1000.0 / (rated_v * fac)) <= 400]
    pool = ok if ok else [min(caps)]
    lo = max(0, len(pool) // 4); hi = max(lo + 1, len(pool) - len(pool) // 4)
    cap = rng.choice(pool[lo:hi])
    I_rated = cap * 1000.0 / (rated_v * fac)
    lf = rng.choice([0.72, 0.76, 0.80, 0.84, 0.88])
    pf = rng.choice([0.82, 0.85, 0.88, 0.90, 0.92])
    I_work = I_rated * lf
    length = rng.choice([15, 20, 25, 30, 35, 40, 45, 50, 60, 70, 80])
    need = I_work * 1.25
    if need <= CALC_AMP[-1][1]:
        S, amp = next((a, b) for a, b in CALC_AMP if b >= need)
        n_par, cable = 1, '%d mm² 铜芯电缆' % S
    else:
        n_par = int(-(-need // CALC_AMP[-1][1]))
        S, cable = 240, '%d 根 240 mm² 铜芯电缆并联' % n_par
    r_km = 18.5 / S  # 铜导体工作温度下的近似电阻 Ω/km
    idx = need / n_par
    i_par = I_work / n_par
    du = fac * i_par * r_km * (length / 1000.0) / rated_v * 100.0
    loss = fac * (i_par ** 2) * r_km * (length / 1000.0) * n_par
    hours = rng.choice([8, 10, 12, 16, 20])
    days = rng.choice([250, 280, 300, 330])
    eta = rng.choice([0.90, 0.92, 0.94])
    p_out = cap * lf * pf
    kwh = p_out * hours * days / eta
    model = model_of(ser, cap)
    rows = [
        ['核算项', '结果', '依据 / 说明'],
        ['示例型号与容量', '%s，%g kVA' % (model, cap), '%s 系列中间常用档位' % ser['code']],
        ['额定输出电流', '%.1f A' % I_rated, '%s %s V，%s' % ('三相' if phase == 3 else '单相', ('%g' % rated_v), '1.732×U×I' if phase == 3 else 'U×I')],
        ['负载率 / 运行电流', '%d%% / %.1f A' % (round(lf * 100), I_work), '按长期运行负载率估算'],
        ['功率因数 / 输出有功', '%.2f / %.1f kW' % (pf, p_out), '用于估算实际做功与年用电量'],
        ['建议电缆', cable, '按 1.25 倍运行电流并留载流量余量'],
        ['敷设距离 / 压降', '%d m / %.2f%%' % (length, du), '铜导体近似电阻，校核末端电压'],
        ['线路损耗', '%.0f W' % loss, '按运行电流与敷设长度估算'],
        ['年输入电量', '%.0f kWh' % kwh, '每天 %d 小时、每年 %d 天、效率 %.2f 估算' % (hours, days, eta)],
    ]
    txt = ('以 %s（%s，%g kVA）为核算对象：%s V 输出时额定电流 %.1f A，按 %d%% 负载率长期运行约 %.1f A；'
           '建议选用 %s，敷设 %d m 时末端压降约 %.2f%%，线路损耗约 %.0f W。按每天 %d 小时、每年 %d 天运行估算，年输入电量约 %.0f kWh。'
           '以上为按系列参数与常见工况做的配套估算，实际以现场负载清单、配电距离与合同技术协议为准。') % (
        model, ser['name'], cap, ('%g' % rated_v), I_rated, round(lf * 100), I_work, cable, length, du, loss, hours, days, kwh)
    return [('h2', '本工况配套核算：按 %s 反推' % ser['name']), ('p', txt), ('table', rows)]


def series_table(K, ids, rng=None):
    head = [['项目', '参数'] for _ in range(0)]
    rows = []
    for sid in ids:
        s = K.series.get(sid)
        if not s:
            continue
        rows.append([('%s（%s）' % (s['name'], s['code'])),
                     '容量 ' + (sv(s, '额定容量') or s['short']),
                     '输出 ' + (sv(s, '输出电压', '') + ' / ' + sv(s, '输出频率', '')).strip(' /'),
                     sv(s, '结构形式', sv(s, '结构形式', '柜式'))])
    return [['系列（型号）', '容量范围', '输出制式', '结构形式']] + rows


def pick_series(K, s, title='', rng=None):
    rng = rng or random.Random(1)
    cand = s.get('prod') or s.get('prod2') or s.get('kw') or ''
    sid = SERIES_ALIAS.get(K.sub, {}).get(cand)
    if sid and sid in K.series:
        return K.series[sid]
    if s.get('prod2'):
        sid = SERIES_ALIAS.get(K.sub, {}).get(s.get('prod2'))
        if sid and sid in K.series:
            return K.series[sid]
    text = title + ' ' + str(s.get('scene', '')) + ' ' + str(s.get('kw', ''))
    # 按场景词挑更贴近的系列
    rules = {
        'bianpin': [
            ('mf-400', ['400Hz', '航空', '军工']),
            ('shore', ['岸电', '船舶', '港口']),
            ('hp-mod', ['模块化', '大功率', '扩容']),
            ('hp-cab', ['大功率', '柜式', '产线老化']),
            ('prog-rack', ['机架', '实验室', '机柜']),
            ('prog-rack', ['机架式', '程控']),
            ('sp-prog', ['单相', '出口', '家电', '医疗', '小功率']),
            ('tp-prog', ['可编程', '程控', '光伏', '逆变器', '并网']),
        ],
        'zhongpin': [
            ('mf-rack', ['机架', '航电测试台', '测试台']),
            ('mf-gpu', ['拖车', '停机坪', '外场', '移动']),
            ('mf-mil', ['军工', '雷达', '阵地', '方舱', '多路']),
            ('mf-gd', ['机库', '航前', '航后', '飞机地面', '通用航空', '低空']),
        ],
        'andian': [
            ('shore-box', ['集装箱', '码头', '港口', '泊位', '300', '500', '800']),
            ('shore-mob', ['移动', '临时', '修船', '转场', '应急', '渔港']),
            ('shore-ship', ['船用', '船舶', '系泊', '舾装', '试验']),
            ('shore-lv', ['内河', '低压', '客渡', '岸电']),
        ],
    }
    for sid, keys in rules.get(K.sub, []):
        if any(k in text for k in keys) and sid in K.series:
            return K.series[sid]
    return rng.choice(K.series_list)


def pick_solution(K, s, title='', ser=None, rng=None):
    rng = rng or random.Random(2)
    text = title + ' ' + str(s.get('scene', '')) + ' ' + str(s.get('kw', ''))
    for sid, keys in SOLUTION_HINTS.get(K.sub, []):
        if any(k in text for k in keys) and sid in K.solutions:
            return K.solutions[sid]
    if ser:
        for sol in K.solution_list:
            if ser['id'] in sol['series']:
                return sol
    return rng.choice(K.solution_list)


def related_links(K, row, ser, sol):
    cat = row['cat']
    return [
        ['%s（%s）产品参数与型号' % (ser['name'], ser['code']), '/products/%s.html' % ser['id']],
        ['%s 行业解决方案' % sol['name'], '/solutions/%s.html' % sol['id']],
        ['%s 栏目全部文章' % cat, '/news/cat-%s.html' % CAT_SLUG.get(cat, 'tech')],
        ['%s 常见问题与选型解答' % K.site['cn'], '/faq.html'],
    ]


def pick_faqs(K, ser, s, rng):
    # 汇总系列 FAQ + 站点 FAQ，去重后随机抽取 2 条：既覆盖常见问题，又避免全站文章 FAQ 完全相同
    pool = [[q, a] for q, a in (ser.get('faq') or [])]
    pool += [[q, a] for q, a in K.faqs]
    rng.shuffle(pool)
    out, seen = [], set()
    for qa in pool:
        if qa[0] in seen:
            continue
        seen.add(qa[0])
        out.append(qa)
        if len(out) >= 2:
            break
    return out


# ---------------------------------------------------------------------------
# 技术词解释（按词性分类，多套句式轮换）
# ---------------------------------------------------------------------------
def tech_kind(t):
    if any(k in t for k in ['隔离变压器', '输出隔离', '船岸隔离', '供电制式', 'Hz转', 'Hz输入', 'Hz输出', '三相三线输出', '三相四线输出', '等电位连接']):
        return 'topo'
    if any(k in t for k in ['散热', '风冷', '水冷', '风道', '环境', '高海拔', '高低温', '湿热', '盐雾', '三防', '防振', '涂层', '户外', '防风', '防台风', '防雨', '防水', '防尘', '防腐蚀', '防凝露', '凝露', '噪声', '低噪声', '底盘', '插头', '电缆', '卷盘', '连接器', '防护等级', 'IP防护']):
        return 'env'
    if any(k in t for k in ['保护', '接地', '绝缘', '耐压', '安规', '防雷', '浪涌', '电弧', '漏电', '急停', '隔离']):
        return 'protect'
    if any(k in t for k in ['通讯', '通信', '协议', '接口', '控制', '编程', 'LIST', '波形编辑', '触摸屏', '监控', '远程', '模拟量', '显示', '刷卡启动', '计量', '计费']):
        return 'control'
    if any(k in t for k in ['结构', '逆变', '调制', 'SPWM', 'IGBT', '整流', '滤波', '变压器', '预充电', '旁路', '静变', '双变换', '并机', '冗余', '均流', '软启动', '同步', '并网', '切换', '跟踪', '孤岛', '逆功率', '相序', '降额', '器件', '老化', '筛选', '试验']):
        return 'topo'
    return 'metric'


def env_kind(t):
    if any(k in t for k in ['底盘', '插头', '电缆', '卷盘', '连接器']):
        return 'mech'
    if any(k in t for k in ['散热', '风冷', '水冷', '风道', '温度', '噪声']):
        return 'thermal'
    return 'site'


TECH_NOTE = {
    'metric': [
        '「{t}」衡量的是电源在稳态或动态工况下输出偏离设定值的程度，数值越小，测试供电越接近理想电网。',
        '「{t}」不是一张孤立的铭牌数字，它要在空载、额定负载和负载突变三种状态下分别核对，才能说明真实水平。',
        '「{t}」决定了被测设备拿到的电压、频率或波形是否可重复；做对比试验时，它比“最大输出”更值得先写进技术协议。',
        '「{t}」是{site}选型表和验收记录里的基础项，建议在满载运行 30 分钟后再读一次稳定值。',
    ],
    'protect': [
        '「{t}」属于安全与保护项：动作阈值、响应时间和恢复方式都应写进技术协议，并在验收时做模拟动作。',
        '「{t}」的价值在故障瞬间才体现出来，平时看不见；核对时要确认它动作后是报警、降功率还是切断输出。',
        '「{t}」既关系人身与设备安全，也关系产线连续运行；不要只确认“有这项”，还要确认定值是否可调、能否远程读状态。',
    ],
    'control': [
        '「{t}」决定电源能不能接入自动化测试系统：接口形式、协议文档和寄存器表要随货提供，现场联调才有依据。',
        '「{t}」看似是附属功能，实际影响测试节拍：远程设定、状态读取和报警记录能否自动采集，直接决定要不要人工值守。',
        '「{t}」需要在询价阶段就确认，因为接口、协议与上位机格式不同，后期追加往往涉及控制板与软件改动。',
    ],
    'env': [
        '「{t}」关系设备能不能在现场长期稳定运行：温度、湿度、粉尘、盐雾与通风条件都会反映到故障率和寿命上。',
        '「{t}」是安装条件与柜体设计的一部分，前期勘测清楚，比后期加装风扇、雨棚或除湿更省事。',
        '「{t}」需要按现场最不利条件取值，而不是按实验室环境；靠海、靠门口和长时间连续运行的工位要单独核算。',
    ],
    'topo': [
        '「{t}」属于主功率链路或控制拓扑的一环，其容量、绝缘等级与散热条件共同决定整机可靠性。',
        '「{t}」是{site}实现电压、频率独立可调的基础；理解它在主回路中的位置，有助于判断故障出在前级还是后级。',
        '「{t}」的设计取舍会直接反映在效率、体积和维护方式上，选型时应结合负载性质与安装空间一起看。',
    ],
}


def tech_note(K, t, rng):
    kind = tech_kind(t)
    tpl = pick(rng, *TECH_NOTE[kind])
    return tpl.format(t=t, site=K.site['cn'])


def scene_note(K, scene, part, rng):
    opts = [
        '在{scene}现场，{party}通常要同时面对负载变化、电网波动和连续运行三类条件，{tech}必须放到这个组合里判断。',
        '把场景换成{scene}，同一台电源的负载曲线、启停频次与散热条件都不同，{tech}的验收口径也应随之调整。',
        '{scene}的供电对象并不总是额定阻性负载，冲击电流、功率因数和三相平衡度都会让{tech}的实测值偏离铭牌。',
    ]
    return pick(rng, *opts).format(scene=scene, party=part, tech=K.site['cn'])


# ---------------------------------------------------------------------------
# 不同栏目的开头结论与摘要
# ---------------------------------------------------------------------------
def make_intro(K, row, rng, ser, sol, s):
    cat = row['cat']
    kw = s.get('kw') or row['kw']
    scene = s.get('scene') or ('%s典型工况' % K.site['cn'])
    tech = s.get('tech') or s.get('tech2') or ''
    fault = s.get('fault') or ''
    metric = s.get('metric') or s.get('metric_eff') or '额定容量与输出制式'
    party = s.get('party') or '现场工程师'
    alt = s.get('alt') or s.get('alt_r') or s.get('prod2') or ''
    trend = s.get('trend') or ''
    onsite = s.get('onsite') or s.get('action') or '调试'
    benefit = s.get('benefit') or '测试结果的可复现性'

    if cat == '技术文章':
        if tech:
            core = ('{kw}在{scene}中的核心看点，是「{tech}」能否在负载变化时保持稳定；它直接决定{benefit}。'
                    ).format(kw=kw, scene=scene, tech=tech, benefit=benefit)
            extra = '本文把{tech}的判断口径、参数写法和现场验证步骤一次讲清。'.format(tech=tech)
        else:
            angle = s.get('angle') or '关键指标'
            core = ('讨论{kw}的{angle}，先要把它放回{scene}的真实负载里：电源的输出能力只有匹配工况才有意义。'
                    ).format(kw=kw, angle=angle, scene=scene)
            extra = '下面按“先定工况、再算容量、最后核对配置”的顺序展开。'
        return core, extra
    if cat == '选型指南':
        core = ('选{kw}的正确顺序是：先按{scene}同时运行的负载算 kVA，再看{metric}定档，最后核对输出制式与安装条件。'
                ).format(kw=kw, scene=scene, metric=metric)
        extra = '按 1.2 倍余量起步，感性负载和变压器类负载再单独放大，比只看“最大功率”稳妥。'
        return core, extra
    if cat == '维护与故障':
        if fault:
            core = ('遇到{fault}，先不要反复复位：按“{check} → 负载 → 输入电源 → 散热风道”的顺序排查，通常几分钟内就能缩小范围。'
                    ).format(fault=fault, check=s.get('check') or '接线端子')
            extra = '下面给出常见成因、可执行的排查步骤，以及需要停机联系厂家的情况。'
        else:
            act = s.get('action') or ('巡检' if '巡检' in row['title'] else '维护保养')
            core = ('在{scene}对{kw}做{act}，重点核对{check}、负载电流与散热风道；{metric}写进检查表。'
                    ).format(kw=kw, scene=scene, act=act, check=s.get('check') or '接线端子', metric=metric)
            extra = '把检查项做成固定清单并留下记录，比出了问题再救火更省停机时间。'
        return core, extra
    if cat == '行业资讯':
        tr = trend or '产业升级'
        core = ('{tr}正在改变{scene}的供电要求：{kw}不再只是“能出电”，而是要可设定、可计量、可验收。'
                ).format(tr=tr, scene=scene, kw=kw)
        extra = '从{party}的采购与运维视角看，变化集中在指标细化、接口IT化和全寿命成本三方面。'.format(party=party)
        return core, extra
    if cat == '对比问答':
        if alt:
            core = ('{kw}和{alt}不是同一类设备，不能只看“都能供电”就互相替代；在{scene}里选哪一个，先看{metric}。'
                    ).format(kw=kw, alt=alt, scene=scene, metric=metric)
            extra = '下面用一张对照表把定位、输出能力、适用场景与维护差异说清楚。'
        else:
            if tech:
                core = ('{party}在{scene}问到{kw}，真正要判断的是「{tech}」：参数表上的数字只有在对应工况下才有意义。'
                        ).format(party=party, scene=scene, kw=kw, tech=tech)
            else:
                core = ('围绕{kw}在{scene}的{n}个常见疑问，答案集中在选型、安装与验收三件事：先定工况，再核参数，最后写验收。'
                        ).format(kw=kw, scene=scene, n=s.get('n') or '多')
            extra = '这篇按“先给答案、再解释原因、最后给出核对清单”的方式回答。'
        return core, extra
    if cat == '应用案例':
        core = ('在{scene}，{kw}通常按“同时运行负载 × 1.2 倍余量”配容量，按目标电压频率定制式，并把{onsite}和验收指标前置到方案里。'
                ).format(scene=scene, kw=kw, onsite=onsite)
        extra = '以下按{party}的视角，复盘这类项目从需求拆解到{onsite}的关键节点。'.format(party=party, onsite=onsite)
        return core, extra
    if cat == '采购与报价':
        core = ('{kw}的报价不能只比 kVA 单价：容量、输出制式、结构防护、通讯配置与交付服务五项，才构成完整预算。'
                ).format(kw=kw)
        extra = '面向{scene}的采购，把参数清单准备齐，比反复问“多少钱”更快拿到可比的报价。'.format(scene=scene)
        return core, extra
    if cat == '公司新闻':
        core = ('记济南能华机电{kw}在{scene}的{onsite}：从{metric}确认、出厂检验到现场交付，关键控制点都在下面。'
                ).format(kw=kw, scene=scene, onsite=onsite, metric=metric)
        extra = '本文按项目交付记录整理，供同类工况的设备负责人参考。'
        return core, extra
    return ('{kw}在{scene}中的应用要点。'.format(kw=kw, scene=scene), '')


def make_summary(intro_core, intro_extra, s, kw):
    txt = (intro_core + intro_extra).strip()
    if len(txt) > 118:
        txt = txt[:116].rstrip('，；、') + '…'
    if kw and kw not in txt:
        txt = kw + '：' + txt
    txt = txt.replace('\n', ' ')
    return txt[:130]


# ---------------------------------------------------------------------------
# 内联块辅助
# ---------------------------------------------------------------------------
def faq_blocks(K, ser, s, rng, n=2):
    return pick_faqs(K, ser, s, rng)


def make_links(K, row, ser, sol):
    return related_links(K, row, ser, sol)


def openers(rng):
    return rng.choice([
        '先给结论：', '直接回答：', '先把答案说清楚：', '结论先行：', '一句话回答：',
    ])


def section_titles(cat, rng, kw, scene, tech, fault, metric, party, action, onsite, benefit):
    """返回该栏目固定口径下的若干小标题（问句/动作句）。"""
    if cat == '技术文章':
        return [
            '%s在%s里解决什么问题' % (tech or '关键指标', scene),
            '%s的参数怎么写进技术要求' % kw,
            '%s现场怎么验证%s' % (scene, tech or '输出品质'),
            '容易踩坑的三个细节',
        ]
    if cat == '选型指南':
        return [
            '先算容量：公式、余量与%s' % metric,
            '再定输出制式与安装条件',
            '系列怎么配：容量与结构对照',
            '选型时最容易漏算的三项',
        ]
    return []


# ---------------------------------------------------------------------------
# 栏目生成器
# ---------------------------------------------------------------------------
def gen_tech(K, row, rng, ser, sol, s, intro_core, intro_extra):
    kw = s.get('kw') or row['kw']
    scene = s.get('scene') or '典型测试现场'
    tech = s.get('tech') or s.get('tech2') or ''
    angle = s.get('angle') or ''
    party = s.get('party') or '测试工程师'
    benefit = s.get('benefit') or '测试结果的可复现性'
    metric = s.get('metric') or s.get('metric_eff') or '额定容量'
    risk = s.get('risk') or '测试数据失真'
    B = []
    B.append(('p', openers(rng) + intro_core + intro_extra))

    if not tech:
        # 带 angle 的技术文章：从成本/误区/安装细节/配置思路切入
        ang = angle or '关键指标'
        B.append(('h2', '一、%s视角下，%s该看什么' % (ang, kw)))
        ang_text = {
            '成本构成': '把%s的成本拆开看，主要是功率器件与磁性元件、柜体与散热、控制与通讯、试验与文件四块；只压某一项，往往会在效率、温升或保护上找回来。' % kw,
            '常见误区': '围绕%s的常见误区，最常见的是把“额定容量”当成“任何负载都能带满”：电机启动、变压器空载合闸和容性负载都会改变实际电流。' % kw,
            '安装细节': '安装%s时，进出风方向、检修通道、输入输出走线和接地方式是四个容易在现场返工的点，最好在到货前确认。' % kw,
            '配置思路': '配置%s时，先分清单相/三相与负载同时率，再决定容量档位、结构形式和通讯接口，最后才比较品牌与价格。' % kw,
        }.get(ang, '从%s角度看%s，重点是把工况、容量与输出制式三件事对齐，再核对保护与通讯配置。' % (ang, kw))
        B.append(('p', ang_text))
        B.append(('ul', [
            '负载侧：列出同时运行的设备、功率因数与启动方式，%s按最大启动电流校核。' % kw,
            '输出侧：确认电压范围、频率范围和相数，别用“可调”代替具体数值。',
            '现场侧：核对环境温度、通风、防护等级与运输通道，%s的%s直接影响安装方案。' % (kw, metric),
            '验收侧：把电压稳定度、波形失真度、保护动作与噪声写进验收表，减少口说无凭。',
        ]))
        B.append(('h2', '二、%s系列的关键参数' % ser['name']))
        B.append(('p', '下表以%s（%s）为例，列出询价与验收时最常核对的参数：' % (ser['name'], ser['code'])))
        B.append(('table', [['参数项', '参考值']] + spec_rows(ser, n=7)))
        B.append(('p', '如果你关心的是%s场景的%s，可先用上表确认基础能力，再让厂家按实际负载清单复核容量。' % (scene, ang)))
        B.append(('h2', '三、落地时建议按这个顺序确认'))
        B.append(('ol', [
            '列出负载清单：设备名称、额定功率、功率因数、启动方式和同时工作数量。',
            '按公式估算容量：单相 kVA = 电压×电流÷1000；三相 kVA = 1.732×线电压×线电流÷1000。',
            '按负载性质留余量：阻性负载预留 10%–20%，电机类取 1.5–2 倍，变压器类按 2 倍以上校核。',
            '核对输出制式与结构：电压、频率、相数、机柜/机架/拖车或集装箱形式。',
            '把%s、保护定值与验收方法写入技术协议。' % ang,
        ]))
        B.append(('h2', '四、容易忽略的三点'))
        B.append(('ul', [
            '只看标称 kVA，不看功率因数与同时率，结果是设备买大了浪费、买小了带不动。',
            '忽略散热与通风：%s在密闭或高温环境运行，降额是必然的。' % kw,
            '忽略接口与培训：调试时才发现通讯协议或接线方式不匹配，会直接拖慢%s进度。' % scene,
        ]))
    else:
        tk = tech_kind(tech)
        B.append(('h2', '一、%s在%s里解决什么问题' % (tech, scene)))
        B.append(('p', tech_note(K, tech, rng)))
        B.append(('p', '放到%s这个具体场景，%s要看的不只是铭牌上有没有这一项，而是下面四类情况：' % (scene, tech)))
        if tk == 'metric':
            B.append(('ul', [
                '稳态带载：在额定负载下连续运行，观察%s与温升是否稳定。' % tech,
                '动态变化：突加或突卸负载时，输出电压恢复时间与过冲幅度是否在允许范围。',
                '输入波动：输入电压在 ±10% 范围内变化时，输出是否仍能保持设定值。',
                '负载性质：电机、变压器等感性负载的启动电流，以及非线性负载对波形的影响。',
            ]))
        elif tk == 'protect':
            B.append(('ul', [
                '动作阈值：%s的整定值是否与负载容量、线缆载流量匹配，是否可调。' % tech,
                '动作方式：触发后是报警、降功率还是切断输出，恢复是否需要手动复位。',
                '选择性：下级设备故障时，%s能否只切除故障支路而不影响整条测试线。' % tech,
                '状态可读：动作记录能否在上位机或触摸屏上查询，便于复盘。',
            ]))
        elif tk == 'control':
            B.append(('ul', [
                '接口形式：RS485/RS232/LAN/模拟量中，%s与现有上位机或 PLC 是否匹配。' % tech,
                '协议文档：寄存器表、控制字、状态字与报警码是否随货提供。',
                '联动逻辑：远程设定电压频率、启停与报警后，本地操作是否仍可接管。',
                '稳定性：长线通讯是否加屏蔽与终端电阻，是否需要在订货时确认隔离通讯口。',
            ]))
        elif tk == 'env':
            ek = env_kind(tech)
            if ek == 'mech':
                B.append(('ul', [
                    '连接匹配：%s的规格、线径与接口是否与%s现场设备匹配。' % (tech, scene),
                    '受力与固定：电缆、插头或底盘在移动、拖拽与运行时是否受力，固定与限位是否可靠。',
                    '防护与寿命：插拔次数、防水密封与防腐蚀要求是否写进采购要求。',
                    '维护便利：易损件能否单独更换，是否影响整条测试线停机。',
                ]))
            elif ek == 'thermal':
                B.append(('ul', [
                    '进出风条件：%s的进出风口是否留足空间，热风是否回流到进风口。' % scene,
                    '环境温度：柜内温度是否超过设备允许范围，粉尘是否加速滤网堵塞。',
                    '连续运行：长时间满载时的温升、降额与维护窗口要提前核算。',
                    '噪声与检修：风机噪声是否满足现场要求，滤网与风机是否便于拆洗更换。',
                ]))
            else:
                B.append(('ul', [
                    '最不利环境：%s的温度、湿度、粉尘、盐雾、防水与防振条件要按现场最不利值确认。' % scene,
                    '安装方式：柜体间距、进出风方向、防雨棚、固定基础与排水是否满足%s要求。' % tech,
                    '密封与防腐：户外或靠海场景需确认涂层、密封与 IP 等级，易损件是否便于更换。',
                    '连续运行：恶劣环境下长时间带载的温升、凝露与降额应提前核算。',
                ]))
        else:
            B.append(('ul', [
                '作用位置：明确%s对应主回路、并机控制还是出厂检验环节，不要只记名称。' % tech,
                '容量与匹配：%s的规格要与额定容量、负载性质匹配，并核对满载效率与损耗。' % tech,
                '保护配合：前级保护与%s的动作时序是否协调，故障时能否快速定位。' % tech,
                '维护与扩展：是否便于检修、是否支持并联扩容或旁路维护。',
            ]))
        B.append(('h2', '二、%s的关键参数怎么写进技术要求' % kw))
        B.append(('p', '把%s写进采购或验收文件时，建议至少明确“测试条件 + 指标值 + 检测方法”三件事；%s的%s可以参考下表。' % (tech, ser['name'], tech)))
        B.append(('table', [['参数项', '参考值 / 说明']] + spec_rows(ser, n=7)))
        B.append(('p', '上表是%s的典型参数。%s在%s工况下若还要兼顾%s，应在技术协议中写明测试时的负载性质、环境温度与连续运行时间。' % (ser['name'], kw, scene, benefit)))
        B.append(('h2', '三、%s现场怎么验证%s' % (scene, tech)))
        if tk == 'metric':
            steps = [
                '空载设定：按被测设备铭牌设定输出电压与频率，记录空载读数作为基准。',
                '额定带载：接入等效负载，连续运行不少于 30 分钟，记录电压、电流、频率与%s。' % tech,
                '负载突变：做一次突加、一次突卸，观察电压跌落、恢复时间和是否有保护误动作。',
                '输入扰动：在允许范围内调整输入电压，确认输出电压与%s没有明显漂移。' % tech,
                '记录归档：保存波形截图、仪表读数和环境温度，形成可追溯的验收记录。',
            ]
        elif tk == 'protect':
            steps = [
                '核对定值：把%s的动作阈值与负载容量、线缆载流量逐项核对，确认可调范围。' % tech,
                '模拟动作：在空载或低负载下模拟过流、过压、过温等条件，确认报警与切断动作正确。',
                '复位验证：排除模拟故障后，确认能按操作规程复位并恢复输出。',
                '记录归档：记下动作阈值、动作方式与恢复方法，写入验收表。',
            ]
        elif tk == 'control':
            steps = [
                '单机检查：确认%s接口、线序与终端电阻，按协议文档设置站号与波特率。' % tech,
                '联调读写：用上位机读取电压、电流、状态字，并下发一次设定值验证。',
                '报警联动：模拟一次告警，确认远程能读到故障码并完成复位。',
                '记录归档：保存通讯点位表、联调截图与异常处理记录。',
            ]
        elif tk == 'env':
            ek2 = env_kind(tech)
            if ek2 == 'mech':
                steps = [
                    '外观与紧固：检查%s的接口、固定件与线缆受力情况，确认无松动或破损。' % tech,
                    '空载操作：按正常流程插拔或移动一次，确认限位、锁止与保护正常。',
                    '带载运行：按额定负载运行 30 分钟，检查连接部位温升与有无异响。',
                    '防护核对：检查密封圈、防水接头与防腐涂层，记录现场环境。',
                    '记录归档：保存现场照片、操作记录与温升数据，纳入验收资料。',
                ]
            elif ek2 == 'thermal':
                steps = [
                    '风道检查：确认进出风口无遮挡、滤网清洁、风机转向正确。',
                    '空载测噪：记录空载运行噪声与风机状态，确认无异常振动。',
                    '带载温升：按最大连续负载运行 30 分钟以上，记录关键点温升。',
                    '清洗维护：按 1–3 个月周期清洗或更换滤网，纳入日常巡检表。',
                    '记录归档：保存温升、环境温度与维护记录，纳入验收资料。',
                ]
            else:
                steps = [
                    '现场复核：检查%s的安装位置、通风间距、防雨防潮与固定方式是否符合%s要求。' % (scene, tech),
                    '空载通电：确认风机转向、显示与急停正常，记录环境温湿度。',
                    '带载运行：按最大连续负载运行 30 分钟以上，记录关键点温升与噪声。',
                    '恶劣条件核对：靠海、户外或高湿场景核对涂层、密封与排水，必要时安排复检。',
                    '记录归档：保存现场照片、温湿度记录与带载数据，纳入验收资料。',
                ]
        else:
            steps = [
                '空载核对：确认%s相关接线、输入输出设定与保护状态正常。' % tech,
                '额定带载：接入负载连续运行，记录输出电压、电流、频率与效率相关读数。',
                '保护配合：模拟一次异常，确认%s与前级保护的动作顺序正确。' % tech,
                '温升与维护：运行 30 分钟后检查散热与关键部位温升，确认检修通道畅通。',
                '记录归档：保存波形、读数与现场照片，形成可追溯的验收记录。',
            ]
        B.append(('ol', steps))
        B.append(('h2', '四、容易踩坑的三个细节'))
        B.append(('ul', [
            '拿空载波形当带载结论：空载 THD 漂亮不代表满载也漂亮，必须带实际负载或等效负载测。',
            '忽略启动电流：电机、变压器类负载直接启动的冲击电流可达额定值数倍，容量余量不足会触发过流保护。',
            '把%s只交给某一方确认：%s、%s与验收方应在方案阶段就把测试条件对齐，避免%s。' % (tech, party, '厂家', risk),
        ]))
    B.append(('h2', '五、常见问题'))
    B.append(('faq', faq_blocks(K, ser, s, rng)))
    B.append(('concl', '一句话总结：在%s用%s，先把负载清单与输出制式定下来，再用%s核对%s，最后把测试条件写进验收文件，设备才真正好用。' % (
        scene, kw, tech or '关键参数', benefit)))
    B.append(('links', make_links(K, row, ser, sol)))
    return B


def gen_select(K, row, rng, ser, sol, s, intro_core, intro_extra):
    kw = s.get('kw') or row['kw']
    scene = s.get('scene') or '工业现场'
    metric = s.get('metric') or s.get('metric_eff') or '额定容量'
    metric2 = s.get('metric2') or ''
    margin = s.get('margin') or '预留余量'
    party = s.get('party') or '设备工程师'
    grid = s.get('grid') or ''
    B = []
    B.append(('p', openers(rng) + intro_core + intro_extra))
    B.append(('h2', '一、先算容量：公式与取值'))
    B.append(('p', pickv(rng,
        '容量计算先从电流或功率出发。单相负载按“容量(kVA) = 电压(V) × 最大电流(A) ÷ 1000”；三相负载按“容量(kVA) = 1.732 × 线电压(V) × 线电流(A) ÷ 1000”。不知道电流时，用设备额定功率(kW) ÷ 功率因数(0.8–0.9)估算。',
        '容量要从电流或功率反推：单相按“容量(kVA) = 电压(V) × 最大电流(A) ÷ 1000”，三相按“容量(kVA) = 1.732 × 线电压(V) × 线电流(A) ÷ 1000”。手头没有电流数据时，可用“额定功率(kW) ÷ 功率因数(0.8–0.9)”粗算。',
        '算容量时先看能否拿到电流：单相容量(kVA) = 电压(V) × 最大电流(A) ÷ 1000；三相容量(kVA) = 1.732 × 线电压(V) × 线电流(A) ÷ 1000。若只知道设备铭牌功率，则按额定功率(kW) ÷ 0.8–0.9 的功率因数折算。')))
    cap = cap_example(ser, rng)
    load_kw = cap * 0.8 / 1.2
    B.append(('p', '算例：以 %s（%s，%s kVA）为例，按功率因数 0.8 折算可带约 %.1f kW 阻性负载；再留 1.2 倍余量，建议长期同时运行的负载不超过 %.1f kW。若是直接启动的电机，容量还需按 1.5–2 倍校核。' % (
        model_of(ser, cap), ser['name'], cap, cap * 0.8, load_kw)))
    B.append(('ol', pickv(rng,
        ['汇总负载：列出%s需要同时通电的设备、额定功率与同时率。' % scene,
         '折算容量：阻性负载按功率因数 0.8–0.9 折算 kVA，再加 1.2 倍余量。',
         '校核冲击：电机类按 1.5–2 倍，变压器类空载合闸按 2 倍以上，必要时启用软启动或缓升缓降。',
         '定档：在系列容量档中选择不小于计算值的上一档，避免长期满载运行。'],
        ['清点同时运行的设备：把%s的设备名称、额定功率与同时率逐项登记。' % scene,
         '把有功功率换成容量：按功率因数 0.8–0.9 折算成 kVA，再乘 1.2 倍安全系数。',
         '单独校核冲击电流：直接启动的电机留 1.5–2 倍，变压器空载合闸留 2 倍以上，或选用软启动、缓升缓降功能。',
         '选定容量档：计算结果向上靠拢到最近一档，不要让电源长期贴着满载运行。'],
        ['列出负载清单：统计%s中同时通电的负载数量与总功率。' % scene,
         '估算所需容量：按 0.8–0.9 功率因数把 kW 换算为 kVA，并预留 1.2 倍余量。',
         '核对启动冲击：电机按 1.5–2 倍、变压器合闸按 2 倍以上校核，必要时加软启动或把升压时间拉长。',
         '确定容量档位：在目标系列里选不低于计算值的上一档，给后续扩容留出空间。'])))
    B.append(('h2', '二、再定输出制式与安装条件'))
    B.append(('p', pickv(rng,
        '确定容量后，第二步是把%s与%s落成具体参数，而不是写“可调”两个字了事。' % (metric, metric2 or '输出制式'),
        '容量算完还要把%s、%s写成可验收的数值，否则报价和方案很容易对不上。' % (metric, metric2 or '输出制式'),
        '下一步是把%s和%s细化到具体档位与接口，避免只看“可调”这类模糊描述。' % (metric, metric2 or '输出制式'))))
    B.append(('ul', pickv(rng,
        ['输出范围：%s的%s需覆盖目标电压与频率；单相 0–300 V、三相 0–520 V，大功率柜式可到 690 V，频率 45–400 Hz（可编程可到 45–500 Hz）。' % (kw, grid or '电压频率'),
         '安装结构：台式、立式机柜、19 英寸机架、拖车式或集装箱式，要按通道、承重与防护条件选。',
         '散热与环境：环境温度、湿度、粉尘、盐雾与海拔都会影响带载能力，密闭空间要单独核算%s。' % margin,
         '接口与保护：RS485/Modbus 是否标配，RS232/LAN/模拟量是否可选；过流、过压、过温、缺相保护定值是否可调。'],
        ['电压与频率：确认%s的%s能覆盖现场所需范围；单相常见 0–300 V、三相 0–520 V，大功率柜式最高可到 690 V，频率 45–400 Hz，可编程机型可扩展到 45–500 Hz。' % (kw, grid or '输出范围'),
         '结构形态：按现场通道、楼板承重和防护要求，在台式、立式柜、19 英寸机架、拖车式或集装箱式之间选择。',
         '环境与散热：温度、湿度、粉尘、盐雾和海拔都会影响实际带载，通风受限的房间要把%s单独计入。' % margin,
         '通讯与保护：明确 RS485/Modbus 是否随主机供货，RS232、LAN、模拟量是否需要选配，以及过流、过压、过温、缺相保护能否按现场整定。'],
        ['输出能力：%s要覆盖目标电压和频率，单相通常 0–300 V、三相 0–520 V，柜式大功率可到 690 V，频率 45–400 Hz（可编程 45–500 Hz）。' % kw,
         '安装方式：结合通道宽度、承重与防护等级，确定采用台式、立柜、19 英寸机架、拖车还是集装箱结构。',
         '使用环境：温度、湿度、粉尘、盐雾、海拔都会改变带载余量，密闭空间需额外核算%s。' % margin,
         '接口配置：核对 RS485/Modbus 标配情况，以及 RS232、LAN、模拟量选配需求；保护方面确认过流、过压、过温、缺相定值可调。'])))
    B.append(('h2', '三、系列怎么配：容量与结构对照'))
    B.append(('p', '同一容量段往往有不同结构形式，按%s的安装与操作方式选，比只看价格更合适：' % scene))
    other_ids = [x['id'] for x in K.series_list if x['id'] != ser['id']][:2]
    B.append(('table', series_table(K, [ser['id']] + other_ids)))
    B.append(('p', pickv(rng,
        '上表只列容量段与结构差异，具体电压稳定度、波形失真度与型号清单以产品页参数表为准。若%s需要%s，优先在%s系列中选型，再与其他系列比较。' % (party, margin, ser['name']),
        '表格用于比较容量档位和结构形式；电压稳定度、波形失真度及具体型号，请以对应产品页的参数表为准。%s若更看重%s，可先在%s系列里筛选，再横向比较其他系列。' % (party, margin, ser['name']),
        '这里只对比容量范围与结构差异，详细电气指标和可订型号以产品页为准。对%s来说，如果%s是硬条件，建议把%s系列作为首选，再对照其余系列。' % (party, margin, ser['name']))))
    B.append(('h2', '四、选型时最容易漏算的三项'))
    B.append(('ul', pickv(rng,
        ['同时率：把所有设备铭牌功率直接相加，往往把容量算大；但把不同时运行的负载当同时运行，又可能算小。',
         '启动与冲击：%s若含电机、压缩机或变压器，必须按最大启动电流校核，而不是只看运行功率。' % scene,
         '扩容与检修：%s和检修空间，避免后续增加工位时整机更换。' % margin],
        ['负载同时率：简单累加铭牌功率容易把容量估大，而忽略同时运行设备又可能选小，需要按实际节拍统计。',
         '启动电流：%s中如果有电机、压缩机或变压器，应按最大启动电流校验，不能只拿稳态功率对照。' % scene,
         '后续扩容与检修：提前留出%s及检修通道，以免新增工位时不得不整机替换。' % margin],
        ['同时系数：不要把所有设备功率简单相加，也不要漏掉会同时开启的负载，按测试流程逐项核实。',
         '冲击余量：面对%s里的电机、压缩机、变压器等负载，按启动电流而非额定功率校核容量。' % scene,
         '维修与扩容空间：柜体周围预留操作通道，并预留%s，为以后增加设备留出余地。' % margin])))
    B.append(('h2', '五、常见问题'))
    B.append(('faq', faq_blocks(K, ser, s, rng)))
    B.append(('concl', '一句话总结：%s选%s，按 1.2 倍余量算容量、按负载性质校核冲击、按%s定结构，再让厂家用实际负载清单复核一次，基本不会选错档。' % (scene, kw, metric)))
    B.append(('links', make_links(K, row, ser, sol)))
    return B


FAULT_RULES = [
    (['通讯', '远程', '控制板', '触摸屏', '显示', '频率设置', '触摸屏死机'], 'control'),
    (['过温', '过热', '温度', '散热', '风机', '风扇', '滤网', '积尘', '噪声'], 'thermal'),
    (['过流', '短路', '跳闸', '带载', '过载', '启动', '掉电', '保护动作', '频繁保护', '带载能力', '空载正常'], 'overload'),
    (['过压', '欠压', '电压偏低', '电压不稳', '突加负载电压跌落', '电压采样', '采样偏差', '电压采样异常', '三相输出不平衡', '电压不平衡'], 'voltage'),
    (['漏电', '绝缘', '接地', '凝露', '防水', '密封'], 'leak'),
    (['插头', '插座', '端子', '电缆', '卷筒', '接触器', '接线', '电弧', '发热', '烧蚀', '卡滞'], 'connect'),
    (['并网', '并船', '同步', '跟踪', '相序', '孤岛', '逆功率', '切换', '无输出', '无法启动', '不能启动', '急停', '不吸合', '并机', '不均流'], 'sync'),
    (['IGBT', '模块', '滤波', '电容鼓包', '主板', '控制板'], 'power'),
]

FAULT_TEXT = {
    'control': (
        '控制回路、通讯参数或显示单元异常。',
        ['急停是否被按下、控制电源与钥匙开关是否到位，控制板供电是否正常。',
         '通讯线 A/B 是否接反、屏蔽层是否单端接地，站号、波特率与校验方式是否与上位机一致。',
         '远程/本地模式切换是否正确，上位机指令格式与寄存器地址是否匹配协议文档。',
         '触摸屏或显示板排线是否松动，环境电磁干扰是否过大；断电重启后观察是否复现。'],
        '涉及控制板、功率板更换时，先记录报警代码与故障现象，再由厂家技术人员确认，不建议带电插拔。',
    ),
    'thermal': (
        '散热风道受阻、风机异常或环境温度过高。',
        ['进风滤网是否积灰堵塞，柜体进出风口是否被遮挡，滤网是否按期清洗（一般 1–3 个月）。',
         '散热风机是否转动、转速是否正常，有无异响或积尘卡滞。',
         '环境温度是否超过设备允许范围，柜内温升是否明显偏高，安装间距是否足够。',
         '是否长期超容量运行或密闭空间散热不足，导致保护动作。'],
        '反复清滤网仍过温时，应检查风机与散热器，必要时联系厂家评估降额或改善通风，不要短接温度保护。',
    ),
    'overload': (
        '负载超过额定容量、启动冲击过大或输出侧存在短路/堵转。',
        ['先断输出，检查负载侧是否有短路、绝缘破损或机械堵转。',
         '核对同时运行负载是否超过额定容量，电机类启动电流是否按 1.5–2 倍校核。',
         '检查输出接线是否松动、接触器触点是否粘连，电流采样线是否正常。',
         '确认保护定值与负载性质是否匹配，故障排除后再复位，不要多次连续强送。'],
        '短路或功率模块损坏引起的过流，不要通过调大保护定值“带病运行”，应先排除负载与短路点。',
    ),
    'voltage': (
        '输入电压异常、采样偏差或三相/单相接线问题。',
        ['用万用表核对输入三相电压是否在 ±10% 范围内，有无缺相或电压偏低。',
         '检查输出接线、端子是否松动，负载是否三相平衡；单相负载是否集中在一相。',
         '检查电压采样线是否松脱、采样保险是否熔断，输出接触器是否吸合到位。',
         '确认设定电压是否低于负载要求，电缆截面与距离是否造成过大压降。'],
        '输入缺相或电压严重偏低时应先解决电网侧问题，不要反复重启电源。',
    ),
    'leak': (
        '绝缘下降、接地不良、电缆受潮或密封失效。',
        ['停电后检查输出电缆、插头、插座是否有进水、破损或受潮，密封圈是否老化。',
         '用绝缘电阻表测量输出对地绝缘，确认接地电阻与等电位连接符合规范。',
         '检查柜内是否凝露、加热除湿装置是否工作，电缆沟或户外接线盒是否积水。',
         '核对漏电保护定值与多台设备并联时的正常泄漏电流，区分误动作与真实泄漏。'],
        '绝缘或漏电故障未查清前不要强行送电；并船/并网前应完成船岸等电位与绝缘检查。',
    ),
    'connect': (
        '插头、端子、接触器或电缆连接部位发热、氧化或机械卡滞。',
        ['断电挂牌后检查接线端子与铜排螺栓是否松动、有无发热变色或氧化。',
         '检查插头/插座触点是否烧蚀、压接是否牢固，电缆外皮是否破损。',
         '电缆卷筒/转盘是否卡滞、滑环是否积碳，限位与导向装置是否移位。',
         '核对电缆截面与长度是否满足压降与载流量要求。'],
        '发现烧蚀、鼓包或焦糊味时不要继续带载运行；更换端子与接触器应使用同规格型号。',
    ),
    'thermal': (
        '散热风道受阻、风机异常或环境温度过高。',
        ['进风滤网是否积灰堵塞，柜体进出风口是否被遮挡。',
         '散热风机是否转动、有无异响；环境温度是否超过允许范围。',
         '是否长期超容量运行或密闭空间散热不足。',
         '柜内温度传感器与风机控制回路是否正常。'],
        '不要短接温度保护或强行继续运行，先恢复通风再复位。',
    ),
    'sync': (
        '相序/接线错误、船岸或并机同步条件不满足，或控制回路未就绪。',
        ['检查输入输出相序、接线与输出接触器状态，确认急停已复位、控制电源正常。',
         '核对船岸电压、频率、相序是否满足同步条件；并机系统检查均流线与并机线。',
         '查看保护定值是否因逆功率、孤岛或电流不平衡动作，复位前先记录报警代码。',
         '切换/并网过程中是否按操作顺序执行，负载是否在允许范围内。'],
        '涉及船岸同步、并网或并机参数，应联系厂家技术人员现场确认后再修改定值。',
    ),
    'power': (
        '功率模块、滤波模块或电容等主回路器件异常。',
        ['先断电静置，确认直流母线电压已释放后再检查。',
         '检查滤波电容有无鼓包、漏液，IGBT 模块有无炸裂、过热痕迹。',
         '核对负载侧有无短路或频繁冲击，散热是否正常。',
         '记录报警代码与发生工况，由厂家技术人员判断是否更换模块或控制板。'],
        '禁止非专业人员拆开功率模块与直流母线，带电操作有触电与弧光风险。',
    ),
}


def fault_bucket(fault):
    for keys, bucket in FAULT_RULES:
        if any(k in fault for k in keys):
            return bucket
    return 'overload'


def gen_maint(K, row, rng, ser, sol, s, intro_core, intro_extra):
    kw = s.get('kw') or row['kw']
    scene = s.get('scene') or '使用现场'
    fault = s.get('fault') or ''
    action = s.get('action') or ''
    check = s.get('check') or '接线端子'
    party = s.get('party') or '运维人员'
    risk = s.get('risk') or '设备带病运行'
    B = []
    B.append(('p', openers(rng) + intro_core + intro_extra))

    if fault:
        bucket = fault_bucket(fault)
        summary, causes, caution = FAULT_TEXT[bucket]
        B.append(('h2', '一、%s的常见原因' % fault))
        B.append(('p', '在%s出现%s，多数不是单一元件损坏，而是%s排查时建议从外部条件查起，再进入柜内。' % (scene, fault, summary)))
        B.append(('ul', causes))
        B.append(('h2', '二、按这个顺序排查（%s）' % (s.get('n') and ('共 %s 步' % s.get('n')) or '建议顺序')))
        B.append(('ol', pickv(rng,
            ['先停机和挂牌：记录报警代码与故障发生时的负载情况，断开输出，等待直流母线放电。',
             '查%s：确认输入电压、断路器、接触器与接线端子状态，有无松动、缺相或过热痕迹。' % check,
             '查负载侧：核对负载是否超过额定容量，有无短路、堵转或功率因数过低。',
             '查散热与控制：检查滤网、风机与控制回路，确认急停、远程/本地模式与设定值正常。',
             '排除外部原因后再复位，空载试运行 5–10 分钟，确认正常后逐级带载。',
             '若同一故障反复出现，保存报警记录与现场照片，联系厂家技术支持，不要短接保护强行运行。'],
            ['停机断电并挂牌：记下报警代码、当时负载与操作步骤，断开输出，等直流母线充分放电。',
             '检查%s：测量输入电压，查看断路器、接触器和接线端子有无松动、缺相或过热。' % check,
             '检查负载：确认总负载没有超过额定容量，排除短路、堵转以及功率因数过低等情况。',
             '检查散热与控制：查看滤网是否堵塞、风机是否运转，核对控制回路、急停、本地/远程模式和设定值。',
             '确认外部条件正常后再复位，空载运行 5–10 分钟，无异常再逐级加载。',
             '如果故障重复出现，请保留报警记录和现场照片并联系厂家，切勿短接保护强行开机。'],
            ['先断电挂牌：保存报警信息，记录故障发生时的负载状态，断开输出并等待母线放电完成。',
             '核对%s：检查输入电压是否正常，断路器、接触器和端子有无松动、缺相或发热。' % check,
             '排查负载侧：看负载是否超容，是否存在短路、堵转或功率因数偏低的问题。',
             '检查散热和控制系统：确认滤网、风机、控制回路及急停、远程/本地切换和设定值均正常。',
             '排除外部原因后复位，先空载运行 5–10 分钟，正常后逐步增加负载。',
             '同一故障反复发生时，留存报警记录与照片并联系厂家技术支持，不要短接保护带病运行。'])))
        B.append(('h2', '三、哪些情况不要自行处理'))
        B.append(('p', caution))
        B.append(('p', pickv(rng,
            '禁止带电插拔控制板、短接过流/过温保护或反复强制复位；%s可能导致%s，应把故障现象记录完整后交给技术人员判断。' % (risk, '故障扩大'),
            '不要带电拔插控制板，也不要短接过流、过温保护或连续强制复位；%s可能让%s加重，建议完整记录现象后交由技术人员处理。' % (risk, '故障扩大'),
            '控制板禁止带电插拔，过流/过温保护不能短接，强制复位也不宜反复使用；%s容易造成%s，应把报警信息和现场情况记录清楚再交给专业人员判断。' % (risk, '故障扩大'))))
        B.append(('h2', '四、日常预防怎么做'))
        B.append(('ul', pickv(rng,
            ['滤网每 1–3 个月清洗或更换，风机运行与积灰情况每季度检查一次。',
             '输入输出端子与铜排螺栓定期检查是否松动、发热或氧化，电缆无破损。',
             '保持环境温度 −10～45 ℃、通风良好、无凝露；长期停用后先除湿再上电。'],
            ['滤网建议每 1–3 个月清洗或更换，风机运行状态和积灰情况每季度查看一次。',
             '定期检查输入输出端子及铜排螺栓，确认没有松动、发热或氧化，同时查看电缆外皮是否破损。',
             '环境温度控制在 −10～45 ℃，保持通风、防止凝露；设备长期停用后先除湿再送电。'],
            ['每 1–3 个月清洁或更换一次滤网，每季度检查风机运转和积灰。',
             '输入输出端子、铜排螺栓要定期复查，发现松动、温升异常或氧化及时处理，并检查电缆有无破损。',
             '使用环境维持在 −10～45 ℃，保证通风和无凝露；长期闲置后先做除湿再上电。'])))
        B.append(('h2', '五、常见问题'))
        B.append(('faq', faq_blocks(K, ser, s, rng)))
        B.append(('concl', '一句话总结：%s先查外部再查柜内——%s、负载、输入、散热逐项排除，排除不了就保留报警记录联系厂家，安全比抢时间重要。' % (fault, check)))
        B.append(('links', make_links(K, row, ser, sol)))
        return B

    # 非故障类：巡检 / 保养 / 改造 / 报价清单等
    act = action or ('巡检' if '巡检' in row['title'] else '维护保养')
    B.append(('h2', '一、%s前先明确边界' % act))
    B.append(('p', pickv(rng,
        '在%s对%s做%s，建议先确认设备型号、额定容量、输入输出制式与现场负载，再按清单逐项核对，避免遗漏。' % (scene, kw, act),
        '在%s开展%s前，先核对%s的型号、额定容量、输入输出制式和实际负载，再按清单逐项检查，减少漏项。' % (scene, act, kw),
        '对%s做%s时，第一步是明确边界：确认%s的型号、容量、输入输出制式及现场负载，然后照清单逐项执行。' % (scene, act, kw))))
    B.append(('ul', pickv(rng,
        ['记录基础信息：%s型号、容量、使用年限、历史报警记录与本次%s范围。' % (kw, act),
         '确认停机条件：是否允许短时停电、是否影响%s正常测试或生产。' % scene,
         '准备工具与备件：万用表、钳形电流表、绝缘电阻表、滤网与常用保险。',
         '明确验收口径：哪些指标必须复测，哪些项目只需目视检查。'],
        ['登记设备信息：%s的型号、容量、投运年限、历次报警以及本次%s包含的项目。' % (kw, act),
         '核实停机安排：现场能否短时停电，是否会打断%s的测试或生产。' % scene,
         '备齐工具备件：万用表、钳形电流表、绝缘电阻表、备用滤网和常用保险。',
         '统一验收标准：列出必须实测的指标和只需目视确认的项目。'])))
    B.append(('h2', '二、%s逐项检查清单' % act))
    B.append(('ul', pickv(rng,
        ['外观与环境：柜体无变形、无进水，进出风口无遮挡，环境温度与湿度正常。',
         '接线与端子：输入输出端子、铜排、接地线紧固，无发热氧化；%s重点检查。' % check,
         '绝缘与安全：绝缘电阻符合要求，保护接地可靠，急停与门联锁有效。',
         '输出性能：设定电压、频率，带载后核对电压稳定度、波形与三相平衡。',
         '散热系统：滤网清洁、风机转动、无异响，柜内无积尘。',
         '控制与通讯：本地/远程切换正常，通讯参数与上位机一致，报警记录已导出。'],
        ['柜体与环境：查看柜体有无变形或进水，确认进出风口畅通，环境温湿度在允许范围。',
         '端子与连接：检查输入输出端子、铜排及接地线是否紧固，有无发热、氧化，重点复查%s。' % check,
         '绝缘与防护：测量绝缘电阻，确认保护接地可靠，验证急停和门联锁动作正常。',
         '输出测试：设定电压与频率，带载后检查电压稳定度、输出波形和三相平衡。',
         '散热检查：清洁滤网，确认风机转动正常、无异响，柜内无明显积尘。',
         '控制与通讯：测试本地/远程切换，核对通讯参数与上位机一致，并导出报警记录。'],
        ['外观环境：确认柜体无变形、无进水，进排风口没有遮挡，温湿度正常。',
         '接线检查：核查输入输出端子、铜排、接地线紧固情况，排除发热、氧化，%s作为重点。' % check,
         '安全绝缘：检查绝缘电阻是否达标，保护接地是否可靠，急停与门联锁是否有效。',
         '输出性能：分别设定电压、频率并带载，核对稳定度、波形和三相平衡。',
         '散热除尘：清洁或更换滤网，检查风机运转和异响，清除柜内积尘。',
         '控制通讯：切换本地/远程模式，确认通讯参数与上位机匹配，导出报警记录。'])))
    B.append(('h2', '三、%s系列的关键指标参考' % ser['name']))
    B.append(('p', pickv(rng,
        '复测时把实测值与下表对照，偏离较大就要进一步检查或联系厂家：',
        '把复测结果与下表逐项比对，偏差明显时应深入排查或联系厂家：',
        '每次复测后对照下表参考值，发现偏离较大的项目要及时复查或咨询厂家：')))
    B.append(('table', [['参数项', '参考值']] + spec_rows(ser, n=6)))
    B.append(('h2', '四、记录怎么留'))
    B.append(('p', pickv(rng,
        '每次%s后至少留下日期、环境温度、负载情况、实测电压/频率、异常项与处理结果；对%s等易损件记录更换周期，下一次%s可按趋势提前准备备件。' % (act, '滤网、风机', act),
        '完成本次%s后，记录日期、环境温度、负载、实测电压/频率及异常处理情况；滤网、风机等易损件另记更换周期，方便下次%s前提前备件。' % (act, act),
        '每轮%s都应留下日期、温度、负载、电压/频率实测值和异常项处理结果，并为滤网、风机等易损件登记更换周期，供下一轮%s准备备件。' % (act, act))))
    B.append(('h2', '五、常见问题'))
    B.append(('faq', faq_blocks(K, ser, s, rng)))
    B.append(('concl', '一句话总结：%s做%s，按“环境—接线—绝缘—输出—散热—通讯”六项逐条打勾，并用%s系列参数表对照实测值，就能把大多数隐患留在停机前处理。' % (scene, act, ser['code'])))
    B.append(('links', make_links(K, row, ser, sol)))
    return B


def gen_industry(K, row, rng, ser, sol, s, intro_core, intro_extra):
    kw = s.get('kw') or row['kw']
    scene = s.get('scene') or '行业现场'
    trend = s.get('trend') or ('%s产业升级' % K.site['cn'])
    party = s.get('party') or '项目负责人'
    benefit = s.get('benefit') or '供电可靠性'
    risk = s.get('risk') or '验收不通过'
    tech = s.get('tech') or s.get('angle') or '输出品质'
    B = []
    B.append(('p', openers(rng) + intro_core + intro_extra))
    B.append(('h2', '一、%s带来的三个变化' % trend))
    B.append(('ol', pickv(rng,
        ['指标更细：从“能出电”变成电压、频率、波形失真度与动态响应都要有实测记录，%s尤其受关注。' % tech,
         '接口更IT化：测试数据要能导出、报警记录能追溯，RS485/Modbus、LAN 或远程监控从选配变成常配。',
         '全寿命成本更受重视：效率、维护周期、备件与培训被一起算进预算，而不只是采购单价。'],
        ['要求更量化：过去只问“能不能供电”，现在要提供电压、频率、波形失真度和动态响应的实测数据，%s成为关注重点。' % tech,
         '数据接口更普及：报警记录需要可追溯、测试数据要能导出，RS485/Modbus、LAN、远程监控逐渐成为常规配置。',
         '开始核算全周期费用：采购单价之外，效率、维保周期、备件与培训费用也纳入预算比较。'],
        ['验证更严格：供电能力不再只看能否点亮设备，电压、频率、波形失真度和动态响应都要留下测试记录，%s尤其关键。' % tech,
         '连接方式更数字化：测试数据要可导出、报警历史要可查询，RS485/Modbus、LAN 或远程监控越来越多地列入标配。',
         '算账看全生命周期：除了初次采购价，运行效率、维护周期、备件和培训支出也被一并纳入评估。'])))
    B.append(('h2', '二、对%s和%s的实际影响' % (party, scene)))
    B.append(('p', pickv(rng,
        '%s在%s采购或改造%s时，会明显感到三个变化：一是询价时开始要求提供负载清单与输出制式；二是验收时要求现场带载测试；三是更关注售后培训与备件供应。' % (party, scene, kw),
        '对%s而言，在%s采购或改造%s的过程中，有三个变化最明显：询价阶段就要提交负载清单和输出制式，验收阶段要做现场带载测试，合同里也更重视培训与备件供应。' % (party, scene, kw),
        '%s在%s选购或升级%s时，会遇到三点新要求：询价要附负载清单与输出制式，验收要现场带载验证，售后培训和备件保障也被提前问清。' % (party, scene, kw))))
    B.append(('ul', pickv(rng,
        ['采购侧：从比“kVA 单价”转向比“同工况下的配置完整度与验收指标”。',
         '运维侧：更愿意提前做巡检、清洗滤网与记录数据，减少%s。' % risk,
         '使用侧：新员工上手时间缩短，需要更直观的操作界面与标准操作规程。'],
        ['采购环节：不再只比较每 kVA 单价，而是比较同一工况下配置是否完整、验收指标是否齐全。',
         '运维环节：更重视按计划巡检、清洗滤网和保留运行数据，以降低%s。' % risk,
         '使用环节：为了缩短新员工上手时间，更看重界面直观程度和标准操作规程。'],
        ['采购方：关注点从“kVA 单价”转向同工况下的配置完整度与验收指标。',
         '运维方：愿意提前安排巡检、清洗滤网并记录数据，减少%s的发生。' % risk,
         '操作方：希望界面更直观、规程更标准，让新员工更快独立操作。'])))
    B.append(('h2', '三、%s如何配置%s' % (scene, kw)))
    B.append(('p', pickv(rng,
        '在%s趋势下，%s的配置可以按以下四点核对，其中%s与%s直接相关：' % (trend, kw, tech, benefit),
        '结合%s的趋势，%s的配置建议从四个维度核对，尤其是与%s、%s相关的部分：' % (trend, kw, tech, benefit),
        '%s背景下，为%s选型时可以按下面四点逐项确认，其中%s和%s需要重点对照：' % (trend, kw, tech, benefit))))
    B.append(('ul', pickv(rng,
        ['容量：按同时运行负载与启动冲击核算，预留 10%–20% 余量；如需扩容，优先考虑并联或模块化结构。',
         '输出制式：按目标电网或船舶/航空制式设定电压与频率，确认调节范围与稳定度。',
         '安装条件：结合%s的场地、通道、散热与防护要求选择柜式、机架式、拖车式或集装箱式。' % scene,
         '数据与验收：确认通讯接口、报警记录与验收测试项，把%s的验收标准写进合同。' % risk],
        ['容量配置：按同时运行负载及启动冲击核算，通常预留 10%–20% 余量，后续扩容可优先考虑并联或模块化。',
         '输出制式：依据目标电网或船舶/航空标准设定电压与频率，核实可调范围和稳定度指标。',
         '安装形式：根据%s的空间、通道、散热和防护条件，在柜式、机架式、拖车式或集装箱式之间选择。' % scene,
         '数据与验收：明确通讯接口、报警记录和测试项目，把%s的验收要求写入合同。' % risk],
        ['容量核算：把同时运行的负载和启动冲击都算进去，预留 10%–20% 余量，必要时采用并联或模块化方案。',
         '输出规格：按目标电网或船舶/航空制式确定电压、频率，并确认调节范围和稳定度。',
         '结构选择：结合%s的场地、运输通道、散热和防护条件，确定柜式、机架式、拖车式或集装箱式。' % scene,
         '数据接口与验收：核对通讯接口、报警记录及验收项目，将%s的判定标准写进合同。' % risk])))
    B.append(('h2', '四、以%s为例看参数' % ser['name']))
    B.append(('p', '下面是%s（%s）的主要参数，可作为%s场景配置的起点：' % (ser['name'], ser['code'], scene)))
    B.append(('table', [['参数项', '参考值']] + spec_rows(ser, n=6)))
    B.append(('h2', '五、趋势下的判断建议'))
    B.append(('p', pickv(rng,
        '对%s来说，%s不是一次性采购结束，而是持续运行的测试基础设施。建议把“可设定、可记录、可维护”作为选型三原则：先满足当前工况，再预留接口与容量余量，最后比较价格与服务。' % (party, kw),
        '在%s看来，%s更像长期使用的测试基础设施，而不是一锤子买卖。选型时可按“可设定、可记录、可维护”三条原则：先覆盖当前工况，再预留接口和容量，最后比较价格与服务。' % (party, kw),
        '对%s而言，采购%s只是起点，后续还要长期稳定运行。建议按“可设定、可记录、可维护”来筛选：先满足现有工艺，再给接口与容量留余量，最后再比价格和售后。' % (party, kw))))
    B.append(('h2', '六、常见问题'))
    B.append(('faq', faq_blocks(K, ser, s, rng)))
    B.append(('concl', '一句话总结：%s之下，%s的选型重点已从“买一台电源”转为“配一套可验证的供电条件”，把%s、通讯和验收写清，才能少返工。' % (trend, kw, tech)))
    B.append(('links', make_links(K, row, ser, sol)))
    return B


# 对比类知识库：alt -> (差异说明, 选A场景, 选B场景, 对照行)
COMPARE_NOTES = {
    '变频器': (
        '变频器用于驱动电机调速，输出是 PWM 脉冲波，电压与频率按 V/F 曲线联动；变频电源用于模拟电网给设备测试供电，输出是低失真正弦波，电压与频率可独立连续调节。',
        '需要模拟不同国家电网、做型式试验或给整机供电时，选变频电源。',
        '只是给一台电机做调速、又不需要正弦波输出时，才考虑变频器。',
        [['定位', '模拟电网 / 测试供电', '电机调速驱动'], ['输出波形', '正弦波，THD ≤ 2%–3%', 'PWM 脉冲波'], ['电压频率', '可独立连续调节', '按 V/F 曲线联动'], ['典型场景', '出口测试、实验室、产线老化', '风机水泵、传送带调速']],
    ),
    '稳压器': (
        '稳压器只稳定电压，不能改变频率，也不能模拟不同国家的电网制式；变频电源可同时设定电压与频率，并输出低失真正弦波。',
        '需要同时改变电压和频率、做出口测试或电网模拟时，选变频电源。',
        '只需在固定 50 Hz 下稳住电压、负载为普通照明或阻性设备时，可用稳压器。',
        [['功能', '稳压 + 稳频 + 波形输出', '仅稳压'], ['频率', '45–400 Hz 可调', '固定 50 Hz'], ['波形', '正弦波，THD ≤ 2%–3%', '随输入，非线性负载下易畸变'], ['典型场景', '出口电器测试、实验室', '照明、电阻炉等简单负载']],
    ),
    'UPS不间断电源': (
        'UPS 的目标是不间断供电与续航，输出通常为固定 50 Hz、波形偏重后备；变频电源的目标是电压、频率可调与低失真输出，用来模拟电网和测试设备。',
        '要给设备做电压频率测试、出口认证或模拟电网波动时，选变频电源。',
        '防止市电中断导致通信、服务器或仪器停机时，选 UPS。',
        [['主要目标', '可调电压频率 / 模拟电网', '停电后备 / 不间断'], ['输出频率', '45–400 Hz 可调', '固定 50 Hz（部分可设）'], ['波形质量', 'THD ≤ 2%–3%（线性负载）', '视机型，正弦波/方波'], ['典型场景', '实验室、产线测试', '机房、通信、医疗备电']],
    ),
    '调压器': (
        '调压器靠自耦或感应调压改变电压，不能改变频率，带非线性负载时波形容易畸变；变频电源通过 AC-DC-AC 变换输出正弦波，电压频率可独立设定。',
        '需要变频、带非线性负载或做出口电网模拟时，选变频电源。',
        '只是给纯阻性负载抬高或降低电压、且不需要稳频时，可用调压器。',
        [['变频能力', '有，45–400 Hz', '无，固定 50 Hz'], ['波形质量', '正弦波，THD ≤ 2%–3%', '自耦调压，波形随负载'], ['控制方式', '数字设定 / 程控', '手动或电动调压'], ['典型场景', '测试电源、实验室', '电炉、加热等阻性负载']],
    ),
    '电动发电机组': (
        '电动发电机组靠电机拖动发电机旋转产生所需频率，效率较低、噪声大、有机械磨损；静变电源没有旋转部件，效率 ≥ 92%、频率稳定度 ≤ 0.01%，维护量小。',
        '新建实验室、机库或测试线，优先选静变电源，响应快、噪声低、易维护。',
        '现场已有可用的发电机组、且预算有限、对频率稳定度要求不高时，可继续使用。',
        [['效率', '≥ 92%（满载）', '通常 70%–85%'], ['频率稳定度', '≤ 0.01%', '受转速影响，通常较低'], ['噪声与维护', '低噪声，无旋转磨损', '噪声大，需定期维护轴承/碳刷'], ['响应速度', '电子调节，毫秒级', '机械惯性，响应慢']],
    ),
    '柴油发电机组': (
        '柴油发电机组是独立电源，适合无市电或应急供电，但输出受转速与负载波动影响；静变电源/岸电电源以市电或电网为输入，输出稳定、无排放，可长期连续供电。',
        '已有市电、需要稳定电压频率或靠港零排放时，选静变电源或岸电。',
        '远离电网、临时施工或无市电的应急场合，选柴油发电机组。',
        [['供电性质', '市电变换，可长期连续运行', '燃油独立电源，适合应急'], ['输出稳定度', '高，电子稳压稳频', '随负载波动较大'], ['排放与噪声', '无排放、噪声低', '有排放，噪声振动明显'], ['典型场景', '实验室、码头岸电、测试线', '无市电现场、应急备电']],
    ),
    '市电直供': (
        '市电直供的电压、频率由电网固定，无法模拟 60 Hz、不同电压等级与波动；变频电源可以按目标制式设定输出并模拟电网偏差。',
        '被测设备需要出口制式、宽范围调压或电网模拟测试时，选变频电源。',
        '设备只在国内 50 Hz 额定工况使用、且测试项目不涉及电压频率变化时，可市电直供。',
        [['电压频率', '可调，0–300/520 V、45–400 Hz', '固定 220/380 V、50 Hz'], ['电网模拟', '可设定偏差、跌落、阶跃', '不可模拟'], ['隔离与保护', '输出隔离，保护可调', '依赖现场配电'], ['典型场景', '认证测试、实验室', '普通生产照明、简单装配']],
    ),
    '普通变频电源': (
        '普通变频电源面向 45–400 Hz 通用测试，电压频率连续可调；400 Hz 中频电源按航空制式设计，固定输出 115 V（相）/200 V（线）、400 Hz 三相四线，强调频率稳定度与航空接口。',
        '需要 115/200 V、400 Hz 航空制式供电，选 400 Hz 中频静变电源。',
        '需要宽范围电压频率、给普通电器或工业设备做测试，选普通变频电源。',
        [['输出制式', '115/200 V、400 Hz 三相四线', '0–300/520 V、45–400 Hz 可调'], ['频率稳定度', '≤ 0.01%', '≤ 0.01%（可调）'], ['典型场景', '机库、航电测试、停机坪', '出口电器、实验室、产线'], ['结构', '柜式/机架式/拖车式', '台式/柜式/机架式']],
    ),
    '航电地面电源车': (
        '航电地面电源车机动性强，适合外场与临时驻点；固定式/拖车式 400 Hz 静变电源在噪声、频稳与维护便利性上更占优，拖车式兼顾机动性。',
        '测试量集中、需要长期稳定供电或低噪声环境时，选 400 Hz 静变电源（可配拖车）。',
        '需要频繁转场、外场保障且没有固定电源点时，选地面电源车更灵活。',
        [['供电质量', '频率稳定度 ≤ 0.01%，THD ≤ 2%', '受发电机组影响，稳定度较低'], ['噪声', '低噪声，适合机库/试验室', '发动机噪声明显'], ['机动性', '固定或拖车式', '自走/拖挂，转场灵活'], ['典型场景', '机库、航电测试台、停机位', '外场保障、临时驻点']],
    ),
    '高压岸电': (
        '高压岸电适合大型远洋船与高功率泊位，通常为 6.6 kV/11 kV 等级；低压岸电（30–1000 kVA）适合中小船舶、内河航运与老码头改造，投资和改造量更小。',
        '中小船舶、内河码头、老码头改造，优先考虑低压岸电方案（30–1000 kVA）。',
        '大型集装箱船、邮轮等大功率船舶，且泊位具备高压接入条件时，采用高压岸电。',
        [['电压等级', '低压 400/440 V', '高压 6.6/11 kV'], ['容量范围', '30–1000 kVA', '通常数 MVA 级'], ['适用船型', '内河船、客滚、中小海船', '大型集装箱船、邮轮'], ['改造难度', '较低，柜式/集装箱/移动式可选', '较高，需高压配电与船岸对接']],
    ),
    '稳压稳频电源': (
        '两者主电路同源，都是 AC-DC-AC 变换输出正弦波；区别在表述侧重点：稳压稳频电源强调输出电压与频率的稳定度，选型时仍要按容量、输出范围和负载性质核对。',
        '需要把电压、频率稳定在设定值并做长时间测试时，按稳压稳频要求核对稳定度指标。',
        '需要宽范围调压调频或电网模拟时，按可编程变频电源的调节范围与编程功能选型。',
        [['主电路', 'AC-DC-AC 正弦波输出', 'AC-DC-AC 正弦波输出'], ['侧重点', '稳压稳频指标', '电压频率宽范围可调'], ['典型场景', '长期稳定测试供电', '出口测试、电网模拟'], ['选型核对', '稳定度、THD、余量', '调节范围、编程段数、接口']],
    ),
    '工频岸电': (
        '工频岸电直接提供港口 380 V/50 Hz 电源，无法满足 60 Hz 船舶制式；岸电变频电源把 50 Hz 转换为 60 Hz、400/440 V，才能给靠港船舶供电。',
        '靠港船舶为 60 Hz 制式时，必须用岸电变频电源完成 50→60 Hz 转换。',
        '船用设备本身为 50 Hz 制式、且只需直接接入港口同频电源时，可用工频岸电。',
        [['输出频率', '60 Hz（可设 50 Hz）', '50 Hz'], ['输出电压', '400/440 V 连续可调', '380 V'], ['船岸隔离', '隔离变压器输出', '依赖配电'], ['适用对象', '60 Hz 船舶、国际航行船', '50 Hz 内河船、港口岸电箱']],
    ),
    '固定式岸电电源': (
        '固定式岸电电源安装在泊位，长期供电、容量可按泊位需求配置；移动式岸电电源带底盘/拖车，适合临时靠泊、修船转场、应急供电与改造过渡期。',
        '泊位固定、靠港船型稳定时，选固定式或集装箱式岸电电源。',
        '临时靠泊、多码头转场或老码头改造过渡期，选移动式岸电电源。',
        [['安装方式', '固定基础/机房', '底盘式/拖车式'], ['容量范围', '30–1000 kVA', '50–250 kVA'], ['适用场景', '固定泊位长期供电', '临时靠泊、修船转场、应急'], ['改造周期', '需土建与基础', '到场即可临时接电']],
    ),
    '船舶自带柴油发电机': (
        '船舶自带柴油发电机靠燃油发电，噪声、振动和排放明显；岸电电源接入港口电力，靠港期间可替代辅机发电，实现零排放并降低用能成本。',
        '船舶靠港期间有岸电条件时，优先用岸电电源替代船舶辅机发电。',
        '航行中、锚地或无岸电泊位，仍需使用船舶自带柴油发电机。',
        [['靠港排放', '零排放', '燃油排放'], ['噪声振动', '低，船舶环境更安静', '明显'], ['用能成本', '按岸电计量，成本较低', '燃油成本较高'], ['典型场景', '靠港作业、停泊待货', '航行、锚泊、无岸电泊位']],
    ),
    '船舶自带柴油发电机': (
        '船舶自带柴油发电机靠燃油发电，噪声、振动和排放明显；岸电电源接入港口电力，靠港期间可替代辅机发电，实现零排放并降低用能成本。',
        '船舶靠港期间有岸电条件时，优先用岸电电源替代船舶辅机发电。',
        '航行中、锚地或无岸电泊位，仍需使用船舶自带柴油发电机。',
        [['靠港排放', '零排放', '燃油排放'], ['噪声振动', '低，船舶环境更安静', '明显'], ['用能成本', '按岸电计量，成本较低', '燃油成本较高'], ['典型场景', '靠港作业、停泊待货', '航行、锚泊、无岸电泊位']],
    ),
}


def compare_pair_note(K, a, b, sa, sb, rng):
    """两个具体系列之间的差异：优先从参数中提炼真实差别。"""
    out = []
    out.append('两者主电路原理相近，差别主要在结构形式、容量段与使用场景，而不是“谁更高级”。')
    out.append('%s（%s）容量覆盖 %s，结构为%s；%s（%s）容量覆盖 %s，结构为%s。' % (
        sa['name'], sa['code'], sv(sa, '额定容量'), sv(sa, '结构形式', '柜式'),
        sb['name'], sb['code'], sv(sb, '额定容量'), sv(sb, '结构形式', '柜式')))
    return out


def gen_compare(K, row, rng, ser, sol, s, intro_core, intro_extra):
    kw = s.get('kw') or row['kw']
    scene = s.get('scene') or '选型现场'
    alt = s.get('alt') or s.get('alt_r') or s.get('prod2') or ''
    prod = s.get('prod') or kw
    tech = s.get('tech') or s.get('tech2') or ''
    party = s.get('party') or '工程师'
    metric = s.get('metric') or s.get('metric_eff') or '负载性质'
    metric2 = s.get('metric2') or ''
    risk = s.get('risk') or '选型不当造成返工'
    benefit = s.get('benefit') or '供电可靠性'
    B = []
    B.append(('p', openers(rng) + intro_core + intro_extra))

    if not alt:
        # 没有对比对象：按“高频疑问解答”处理
        tt = tech or '输出品质'
        B.append(('h2', '一、为什么%s在%s要重点看%s' % (kw, scene, tt)))
        B.append(('p', tech_note(K, tt, rng)))
        B.append(('p', '%s在%s使用%s，最常见的担心集中在两点：一是测试条件是否可复现，二是%s会不会出现。把%s纳入技术协议，比事后解释更有效。' % (party, scene, kw, risk, tt)))
        B.append(('h2', '二、%s怎么核对' % tt))
        B.append(('ul', [
            '看测试条件：确认厂家的%s数据是在什么负载、什么环境温度下测得，能否复现。' % tt,
            '看动态表现：突加突卸负载时电压跌落与恢复时间是否满足被测设备要求。',
            '看现场条件：%s的负载性质、接线距离与散热条件会放大或缩小%s的影响。' % (scene, tt),
            '看保护与记录：保护定值可调、报警记录可导出，出了问题能定位。',
        ]))
        B.append(('h2', '三、%s的关键参数参考' % ser['name']))
        B.append(('table', [['参数项', '参考值']] + spec_rows(ser, n=6)))
        B.append(('h2', '四、给%s的三条建议' % party))
        B.append(('ol', [
            '询价时直接给出负载清单与%s，不要让厂家猜。' % metric,
            '要求提供同容量段的出厂检验记录或现场带载测试方案。',
            '把%s与%s写入验收标准，并约定测试仪器与判定方法。' % (tt, benefit),
        ]))
        B.append(('h2', '五、常见问题'))
        B.append(('faq', faq_blocks(K, ser, s, rng)))
        B.append(('concl', '一句话总结：%s在%s选%s，先把%s的测试条件问清楚并写进协议，再比较价格，才能避免%s。' % (kw, scene, ser['name'], tt, risk)))
        B.append(('links', make_links(K, row, ser, sol)))
        return B

    # 有明确对比对象
    alias = SERIES_ALIAS.get(K.sub, {})
    id_a = alias.get(prod) or ser['id']
    id_b = alias.get(alt)
    note = COMPARE_NOTES.get(alt)
    B.append(('h2', '一、核心差异对照'))
    if id_b and id_b in K.series and id_a in K.series:
        sa, sb = K.series[id_a], K.series[id_b]
        B.append(('p', ' '.join(compare_pair_note(K, prod, alt, sa, sb, rng))))
        rows = [
            ['容量范围', sv(sa, '额定容量'), sv(sb, '额定容量')],
            ['输出制式', (sv(sa, '输出电压', '') + ' / ' + sv(sa, '输出频率', '')).strip(' / '), (sv(sb, '输出电压', '') + ' / ' + sv(sb, '输出频率', '')).strip(' / ')],
            ['结构形式', sv(sa, '结构形式', '柜式'), sv(sb, '结构形式', '柜式')],
            ['电压稳定度', sv(sa, '电压稳定度', '—'), sv(sb, '电压稳定度', '—')],
            ['典型场景', sa.get('short', ''), sb.get('short', '')],
        ]
        B.append(('table', [['对比项', '%s（%s）' % (sa['name'], sa['code']), '%s（%s）' % (sb['name'], sb['code'])]] + rows))
        B.append(('h2', '二、什么场景选%s' % prod))
        B.append(('p', '%s适合%s等需要%s的工况：%s。若容量或安装方式接近，先在%s中选择不小于计算容量的上一档。' % (sa['name'], scene, metric, sa.get('lead', sa.get('short', ''))[:70], sa['code'])))
        B.append(('h2', '三、什么场景选%s' % alt))
        B.append(('p', '%s适合%s等对%s有不同要求的工况：%s。' % (sb['name'], scene, metric2 or '安装结构或容量', sb.get('lead', sb.get('short', ''))[:70])))
        B.append(('h2', '四、选型时先确认的三个参数'))
        B.append(('ul', [
            '容量与余量：按同时运行负载×1.2 倍余量，再按启动电流校核。',
            '输出制式：%s要求的具体电压、频率与相数，是否在所选系列范围内。' % scene,
            '安装与维护：%s决定结构形式，%s决定通讯与保护配置。' % (metric, metric2 or '接口需求'),
        ]))
    elif note:
        diff, choose_a, choose_b, rows = note
        B.append(('p', '%s和%s最关键的差别在于：%s' % (kw, alt, diff)))
        B.append(('table', [['对比项', kw, alt]] + rows))
        B.append(('h2', '二、什么情况选%s' % kw))
        B.append(('p', '%s 在%s场景下，%s。' % (choose_a, scene, ('可参考 %s（%s）的参数：%s' % (ser['name'], ser['code'], ser['short'])))))
        B.append(('h2', '三、什么情况选%s' % alt))
        B.append(('p', choose_b))
        B.append(('h2', '四、用%s核对这三项' % metric))
        B.append(('ul', [
            '%s：把负载性质、容量、同时率列清楚，确认是选%s还是%s的分水岭。' % (metric, kw, alt),
            '关键指标：%s的输出稳定度、波形失真度与保护配置要能落在技术协议里。' % kw,
            '风险与余量：考虑%s，容量与控制方式都要留出余量。' % risk,
        ]))
        B.append(('p', '以 %s（%s）为例，其容量覆盖 %s，输出为 %s，可作为%s场景的备选；是否最终选用，仍需按负载清单复核。' % (
            ser['name'], ser['code'], sv(ser, '额定容量'), ser['short'], scene)))
    else:
        B.append(('p', '%s与%s的定位不同，建议按%s和%s两条线比较：前者看容量与输出能力，后者看现场条件与长期成本。' % (kw, alt, metric, metric2 or '使用场景')))
        B.append(('ul', [
            '输出能力：确认%s的电压、频率、相数与波形是否满足被测设备。' % kw,
            '使用条件：评估%s的安装空间、供电条件与维护方式。' % alt,
            '总成本：把采购、能耗、维护与停机损失一起算。',
        ]))
    B.append(('h2', '五、常见问题'))
    B.append(('faq', faq_blocks(K, ser, s, rng)))
    B.append(('concl', '一句话总结：%s和%s不是互相替代的关系，先按%s判断，再结合%s、容量余量与安装条件做决定。' % (kw, alt, metric, metric2 or '输出制式')))
    B.append(('links', make_links(K, row, ser, sol)))
    return B


def gen_case(K, row, rng, ser, sol, s, intro_core, intro_extra):
    kw = s.get('kw') or row['kw']
    scene = s.get('scene') or '项目现场'
    party = s.get('party') or '项目负责人'
    onsite = s.get('onsite') or s.get('action') or '调试'
    benefit = s.get('benefit') or '运行稳定性'
    risk = s.get('risk') or '现场返工'
    metric = s.get('metric') or '负载与安装条件'
    B = []
    B.append(('p', openers(rng) + intro_core + intro_extra))
    B.append(('h2', '一、%s的需求拆解' % scene))
    B.append(('p', pickv(rng,
        '这类工况的共同点是：负载不是单一设备，而是多台设备按节拍同时或交替运行。%s在前期通常会围绕以下四项把需求问清：' % party,
        '在%s，负载往往由多台设备按测试节拍轮换或同时投入，前期需求梳理做细，后面调试会省很多事。%s一般先确认四个维度：' % (scene, party),
        '%s的%stypically需要给多台设备同时或分时供电，因此前期要先把边界条件列清。%s习惯按下面四项逐条确认：' % (scene, party, 'typically') if False else '%s的测试对象通常不止一台设备，负荷会随节拍切换。%s在立项阶段会重点确认以下四项：' % (scene, party))))
    B.append(('ul', pickv(rng,
        ['负载清单：同时运行的设备功率、功率因数、启动方式与同时率。',
         '输出要求：目标电压、频率、相数，以及是否需要在不同制式之间切换。',
         '现场条件：安装位置、通道与承重、环境温度、粉尘/盐雾/湿度、防护要求。',
         '验收口径：带载测试项目、持续运行时间、保护动作与资料交付。'],
        ['负载构成：列出同时通电的设备、单台功率、功率因数、启动方式以及同时使用系数。',
         '电气输出：确定所需电压、频率、相数，并说明是否要在多种电网制式之间切换。',
         '安装环境：明确摆放位置、通道和承重，核实温度、粉尘、盐雾、湿度及防护等级要求。',
         '验收标准：约定带载测试项目、连续运行时长、保护动作验证方式以及需要交付的资料。'],
        ['用哪些负载：统计同时运行的设备数量、功率、功率因数和启动电流，标明哪些设备不会同时开启。',
         '要什么电：给出目标电压、频率和相数，说明是否需要单相/三相切换或模拟不同国家电网。',
         '装在哪里：确认现场空间、运输通道、楼板承重、温湿度、粉尘/盐雾以及外壳防护要求。',
         '怎样算通过：提前写清带载测试内容、运行时间、保护动作检查和随机文件清单。'])))
    B.append(('h2', '二、配置方案与参数依据'))
    B.append(('p', pickv(rng,
        '按上述条件，方案通常落在%s（%s）这一系列：%s。' % (ser['name'], ser['code'], ser['short']),
        '结合前面四项条件，推荐从%s（%s）中选配，该系列覆盖%s。' % (ser['name'], ser['code'], ser['short']),
        '按负载和现场条件匹配，配置重点通常落在%s（%s）：%s。' % (ser['name'], ser['code'], ser['short']))))
    B.append(('table', [['参数项', '配置 / 参考值']] + spec_rows(ser, n=7)))
    cap = cap_example(ser, rng)
    B.append(('p', '以 %s（%s kVA）为例，按功率因数 0.8 可带约 %.1f kW；若现场同时率按 80%% 估算，同时运行负载约 %.1f kW 时余量较合适。最终容量以负载清单复核为准。' % (
        model_of(ser, cap), cap, cap * 0.8, cap * 0.8 / 1.2 * 0.96)))
    B.append(('h2', '三、从%s到验收：实施节点' % onsite))
    _mx = metric.replace('安装条件与', '').replace('安装条件', '').strip('与')
    _mtail = ('与' + _mx) if _mx else ''
    B.append(('ol', pickv(rng,
        ['需求确认：锁定负载清单、输出制式、安装条件%s，形成技术协议。' % _mtail,
         '方案与生产：确认容量档位与结构形式，按技术协议排产。',
         '出厂检验：做功能、保护、绝缘与带载测试，随箱提供接线图、说明书与检验记录。',
         '到货与安装：核对铭牌、附件与柜体外观；按接线图完成输入输出与接地，检查通风间距。',
         '现场%s：先空载核对设定值，再逐级带载；按验收表记录电压、频率、波形与温升。' % onsite,
         '培训与移交：培训%s，交代日常巡检、滤网清洗与故障报修流程。' % party],
        ['需求冻结：把负载清单、输出制式和安装条件%s写入技术协议。' % _mtail,
         '设计与排产：确定容量档位、柜体结构后下单生产。',
         '出厂验证：完成功能、保护、绝缘和带载试验，随机附接线图、说明书与检验记录。',
         '收货安装：核对铭牌、附件和外观，按图接入输入输出与保护接地，并检查散热间距。',
         '现场%s：空载先核对显示与设定值，再分级加载，按验收表记录电压、频率、波形和温升。' % onsite,
         '培训移交：对%s进行操作培训，说明巡检、滤网清洗和报修流程。' % party],
        ['条件确认：与%s核对负载清单、输出制式、安装条件%s并签技术协议。' % (party, _mtail),
         '排产制造：锁定容量与结构配置，按协议安排生产。',
         '出厂试验：逐项验证功能、保护、绝缘与带载能力，整理接线图、说明书和检验记录随箱发出。',
         '到货就位：检查铭牌、附件和柜体，按接线图完成输入输出与接地，确认通风间距。',
         '%s：先空载检查设定，再分级带载，按表格记录电压、频率、波形及温升。' % onsite,
         '培训与交接：教会%s日常巡检、滤网清洁和常见报警处理，并移交操作规程。' % party])))
    B.append(('h2', '四、容易返工的细节'))
    B.append(('ul', pickv(rng,
        ['输入容量与电缆截面未提前核对：到现场才发现配电箱容量不够，需临时改线。',
         '输出回路未确认：%s若含多路负载，需提前定好接触器、端子与线径。' % scene,
         '接口与通讯未对齐：RS485/Modbus 的线序、站号与寄存器表要在出厂前确认。',
         '培训缺位：操作人员不熟悉菜单与报警处理，容易把小问题当成设备故障。',
         '忽略%s：前期没写进验收表，后期容易因标准不一致产生争议。' % risk],
        ['现场配电容量没提前核实：电缆截面和断路器选小，设备到场后只能临时改线。',
         '多路输出没有规划：%s如果同时带多路负载，接触器、端子和线径要提前定型。' % scene,
         '通讯协议未对齐：RS485/Modbus 的线序、站号和寄存器表应在出厂前双方确认。',
         '操作培训不到位：使用者不熟悉菜单和报警含义，容易把正常提示误判为硬件故障。',
         '验收项漏写%s：前期未纳入验收表，后期常因判定标准不同产生分歧。' % risk],
        ['电源侧容量与线径核算滞后：到现场才发现配电箱或电缆余量不足，返工成本很高。',
         '输出回路定义不清：%s存在多路负载时，应提前确定接触器、端子与电缆规格。' % scene,
         '接口资料缺失：RS485/Modbus 线序、站号及寄存器表需要在发货前确认。',
         '培训流于形式：操作人员不会看报警记录和处理常见提示，小问题也会拖成停机。',
         '没有把%s写进验收标准：前期遗漏，后期容易各执一词。' % risk])))
    B.append(('h2', '五、效果核对：验收看什么'))
    B.append(('p', pickv(rng,
        '交付后以%s为主，同时记录电压稳定度、频率稳定度、THD、温升与保护动作。%s场景建议连续带载运行 30 分钟以上再签字确认。' % (benefit, scene),
        '验收阶段重点关注%s，并同步记录电压稳定度、频率稳定度、THD、温升和保护动作；%s建议至少连续带载 30 分钟后再签收。' % (benefit, scene),
        '最终效果以%s衡量，测试记录应包含电压/频率稳定度、THD、温升与保护动作，%s可要求连续运行 30 分钟以上。' % (benefit, scene))))
    B.append(('h2', '六、常见问题'))
    B.append(('faq', faq_blocks(K, ser, s, rng)))
    B.append(('concl', '一句话总结：%s的%s项目，按“需求拆解—选型核算—出厂检验—现场%s—培训移交”五步走，把%s前置确认，就能少返工、一次验收通过。' % (scene, kw, onsite, metric)))
    B.append(('links', make_links(K, row, ser, sol)))
    return B


def gen_buy(K, row, rng, ser, sol, s, intro_core, intro_extra):
    kw = s.get('kw') or row['kw']
    scene = s.get('scene') or '采购项目'
    party = s.get('party') or '采购经理'
    metric = s.get('metric') or '负载与使用条件'
    n = s.get('n') or 5
    risk = s.get('risk') or '预算超支或验收不通过'
    B = []
    B.append(('p', openers(rng) + intro_core + intro_extra))
    B.append(('h2', '一、%s报价由哪几项构成' % kw))
    B.append(('p', pickv(rng,
        '同一标称容量的%s，不同配置的价格可能相差不少。建议按下面五项拆开比价，而不是只比总价：' % kw,
        '%s的报价不能只盯总价：同样是标称容量，配置差异会明显拉开价格。建议拆成五项逐条对照：' % kw,
        '比较%s报价时，先把价格拆开看会更清楚。下面五项通常是差价的主要来源：' % kw)))
    B.append(('ul', pickv(rng,
        ['容量与功率器件：容量段、过载能力、整流/逆变模块与滤波器件选型。',
         '输出制式与隔离：电压/频率调节范围、单相或三相、是否带输出隔离变压器。',
         '结构与防护：台式、机柜、机架、拖车或集装箱，防护等级与防腐/防雨要求。',
         '控制与通讯：RS485/Modbus 是否标配，LAN、模拟量、干接点、远程监控等选配。',
         '交付与服务：出厂检验、说明书与图纸、包装运输、安装调试、培训与备件。'],
        ['容量与核心器件：包括容量档位、短时过载能力、整流/逆变模块及滤波元件品牌与规格。',
         '输出与隔离：电压/频率范围、单相还是三相、是否配置输出隔离变压器。',
         '柜体与防护：台式、机柜、机架、拖车或集装箱形式，以及防护等级、防腐和防雨要求。',
         '控制与通讯：RS485/Modbus 是否标配，LAN、模拟量、干接点、远程监控等是否需要选配。',
         '交付与服务：出厂检验、说明书和图纸、包装运输、安装调试、培训及备件供应。'])))
    B.append(('h2', '二、询价前准备这份参数清单'))
    B.append(('p', pickv(rng,
        '把下表填好发给厂家，对方才能在相同口径下给出可比的选型与报价：',
        '询价前把下面这张表填完整，厂家才能按同一口径核算配置和价格：',
        '先整理好下表中的信息再发给厂家，得到的选型建议和报价才具有可比性：')))
    B.append(('table', [
        ['项目', '需要说明的内容'],
        ['负载类型', '阻性/感性/容性/非线性；设备名称、额定功率、功率因数、同时工作数量'],
        ['容量与余量', '同时运行总功率、启动方式（直启/变频/软启）、是否预留扩容'],
        ['输入电源', '%s现场可提供的电压、频率与配电容量' % scene],
        ['输出制式', '所需电压范围、频率范围、相数、是否需要不同制式切换'],
        ['安装环境', '室内/户外、温度湿度、粉尘/盐雾、通道与承重、防护等级'],
        ['结构与接口', '台式/机柜/机架/拖车/集装箱；RS485、LAN、模拟量等通讯要求'],
        ['交付与验收', '交期、到货地点、是否需安装调试与培训、验收测试项目'],
    ]))
    B.append(('h2', '三、比价时最容易漏掉的三项'))
    B.append(('ul', pickv(rng,
        ['余量与过载能力：同样标称容量，能否承受电机启动或短时过载，决定了会不会频繁跳闸。',
         '散热与结构：%s的安装环境若通风差或粉尘大，需要更高防护或更大散热余量。' % scene,
         '文件与服务：接线图、说明书、通讯协议、检验记录和培训是否包含在报价内；不含的话要单独计价。'],
        ['过载与启动余量：标称容量相同，耐受过流和电机启动冲击的能力不同，直接影响是否会频繁保护跳闸。',
         '现场散热与防护：%s如果通风条件一般或粉尘较多，应确认是否需要更高防护等级或额外散热余量。' % scene,
         '随机资料与培训：接线图、说明书、通讯协议、检验记录和培训是否已含在报价中，未含的要单独列价。'],
        ['短时过载能力：同为标称容量，能否承受启动冲击和短时过载，决定了运行稳定性。',
         '结构与散热匹配：%s若空间封闭、粉尘或湿度偏高，需要相应提高防护或预留散热能力。' % scene,
         '服务范围：确认图纸、说明书、通讯协议、出厂检验记录、培训是否随报价提供，避免后期追加费用。'])))
    B.append(('h2', '四、以%s为配置参考' % ser['name']))
    B.append(('p', '若工况落在%s（%s）的覆盖范围（%s），可先让厂家按此系列报价，再根据%s调整配置：' % (ser['name'], ser['code'], ser['short'], metric)))
    B.append(('table', [['参数项', '参考值']] + spec_rows(ser, n=6)))
    B.append(('h2', '五、合同里建议写清的五件事'))
    B.append(('ol', pickv(rng,
        ['技术协议：容量、输入输出制式、稳定度、THD、保护项与通讯接口逐条列明。',
         '验收方法：带载测试的负载性质、持续时间、记录指标与判定标准。',
         '交付清单：主机、附件、电缆、说明书、图纸、检验记录与备件。',
         '交期与运输：到货时间、地点、包装方式与卸货责任。',
         '服务与变更：安装调试、培训、质保期、备件供应及配置变更的书面确认流程。'],
        ['技术参数附件：把容量、输入输出制式、电压/频率稳定度、THD、保护功能和通讯接口写清楚。',
         '验收条款：约定带载测试的负载类型、运行时长、需要记录的指标以及合格判定标准。',
         '供货范围：列明主机、附件、电缆、说明书、图纸、检验记录和备品备件。',
         '交期与物流：写明到货日期、收货地点、包装要求和卸货责任方。',
         '服务及变更：包含安装调试、培训、质保期、备件供应，并约定配置变更需书面确认。'],
        ['技术协议：逐项写明容量、输入输出制式、稳定度指标、THD、保护项目和通讯接口。',
         '测试与验收：明确带载负载性质、持续时间、记录哪些指标以及谁来判定合格。',
         '交付明细：主机、附件、电缆、说明书、图纸、检验记录和备件逐项列入清单。',
         '交货安排：注明交期、到货地点、包装方式以及运输和卸货责任。',
         '售后与变更：约定安装调试、培训、质保、备件，以及配置调整的书面确认流程。'])))
    B.append(('h2', '六、常见问题'))
    B.append(('faq', faq_blocks(K, ser, s, rng)))
    B.append(('concl', '一句话总结：%s采购先准备负载清单与输出制式，按“容量、结构、通讯、文件、服务”五项拆开比价，再把验收方法写进合同，才能避免%s。' % (kw, risk)))
    B.append(('links', make_links(K, row, ser, sol)))
    return B


def gen_company(K, row, rng, ser, sol, s, intro_core, intro_extra):
    kw = s.get('kw') or row['kw']
    scene = s.get('scene') or '项目现场'
    onsite = s.get('onsite') or s.get('action') or '交付'
    metric = s.get('metric') or '负载与安装条件'
    party = s.get('party') or '设备负责人'
    benefit = s.get('benefit') or '运行稳定'
    B = []
    B.append(('p', openers(rng) + intro_core + intro_extra))
    B.append(('h2', '一、项目需求确认：先对齐%s' % metric))
    B.append(('p', pickv(rng,
        '项目启动时，%s与客户%s先对齐%s：%s。这一步看似琐碎，但直接决定后续容量档位与柜体结构。' % (
            '能华机电' if K.sub != 'zhongpin' else '济南能华机电', party, metric,
            '是把现场真实工况写进技术协议，而不是只按型号名称下单'),
        '%s在立项阶段会先和%s把%s确认清楚，核心是把实际工况写进技术协议，而不是仅凭型号名称下单，这会直接影响容量档位和柜体结构。' % (
            '能华机电' if K.sub != 'zhongpin' else '济南能华机电', party, metric),
        '项目一开始，%s就要和%s核对%s。把现场真实负载和安装条件落实到协议里，才能确定后续的容量档位与结构方案，避免按型号名称草率下单。' % (
            '能华机电' if K.sub != 'zhongpin' else '济南能华机电', party, metric))))
    B.append(('ul', pickv(rng,
        ['设备用途：%s的负载类型、同时运行数量与测试节拍。' % scene,
         '电气条件：输入配电容量、输出电压频率范围、相数与接地方式。',
         '安装条件：摆放位置、通道、通风散热、环境温湿度与防护要求。',
         '交付边界：供货范围、接口对接、%s内容与验收方式。' % onsite],
        ['负载情况：了解%s中被测设备的类型、数量以及同时工作和轮换的节拍。' % scene,
         '供电条件：确认现场配电容量、输入电压、输出电压/频率范围、相数和接地形式。',
         '安装环境：核实设备摆放位置、运输通道、散热通风、温湿度及防护等级。',
         '交付分工：明确供货边界、接口责任、%s内容以及最终验收方式。' % onsite])))
    B.append(('h2', '二、出厂前做了什么'))
    B.append(('p', pickv(rng,
        '%s（%s）按技术协议排产后，出厂前完成以下检验，检验记录随箱交付：' % (ser['name'], ser['code']),
        '%s（%s）排产完成后，出厂前会逐项做下列检验，相关记录随设备一起交付：' % (ser['name'], ser['code']),
        '针对%s（%s）的技术协议，出厂前依次安排以下检验项目，检验结果随箱提供：' % (ser['name'], ser['code']))))
    B.append(('ol', pickv(rng,
        ['来料与装配检查：功率器件、磁性元件、柜体与接线按图核对。',
         '功能测试：设定输出电压、频率，核对显示值与仪表读数一致。',
         '保护测试：过流、过压、过温、缺相等保护动作按定值模拟验证。',
         '带载与老化：按约定负载运行，记录电压稳定度、频率与温升。',
         '绝缘与耐压：按规范完成绝缘电阻与耐压测试，检查保护接地。',
         '资料与包装：说明书、接线图、检验记录、附件清点后按要求包装。'],
        ['来料核对：功率模块、磁性元件、柜体和线束按图纸逐项检查。',
         '上电功能试验：设定不同电压、频率，确认面板显示与标准仪表读数一致。',
         '保护动作验证：分别模拟过流、过压、过温、缺相，检查保护是否按整定值动作。',
         '带载老化：接入约定负载连续运行，记录电压稳定度、频率和温升数据。',
         '安全试验：测量绝缘电阻、进行耐压测试，并确认保护接地可靠。',
         '资料包装：清点附件，将说明书、接线图、检验记录一并包装随箱发出。'],
        ['装配与来料检验：按图核对功率器件、磁性元件、柜体和接线。',
         '功能试验：分别设定输出电压和频率，比对显示值与外部仪表读数。',
         '保护模拟：逐一模拟过流、过压、过温、缺相，确认动作值与设定相符。',
         '带载与老化试验：按协议负载运行，记录电压稳定度、频率及温升。',
         '绝缘耐压检查：按标准完成绝缘电阻和耐压试验，复查保护接地。',
         '随机资料与包装：核对附件，把说明书、接线图和检验记录随箱包装。'])))
    B.append(('h2', '三、现场%s要点' % onsite))
    if '培训' in onsite:
        B.append(('ul', [
            '先讲安全：断电挂牌、接地检查、急停位置与上电顺序。',
            '再讲操作：开停机、设定电压频率、调用预置与查看报警记录。',
            '最后做实操：让%s亲手完成一次空载设定与带载检查，确认会看读数、会处理常见报警。' % party,
            '留下操作规程与联系人，便于后续报修与备件申请。',
        ]))
    elif any(k in onsite for k in ['出厂检验', '通电测试', '计量校准']):
        B.append(('ol', [
            '核对铭牌与合同：型号、容量、输入输出电压频率与附件清单一致。',
            '空载通电：检查显示、风机、急停与门联锁，记录空载电压频率。',
            '带载测试：按验收表逐级加载，记录电压、电流、频率、THD 与温升。',
            '校准与签字：需要计量的项目由具备资质的仪表复核，双方签字确认。',
        ]))
    else:
        B.append(('ol', pickv(rng,
            ['到货验收：检查柜体外观、铭牌与附件，确认运输无损伤。',
             '安装接线：按接线图连接输入、输出与保护接地，核对线径与相序。',
             '空载调试：上电核对设定值、显示与风机转向，确认无报警。',
             '带载调试：逐级加载，核对%s与%s，记录测试数据。' % (benefit, '保护动作'),
             '验收移交：整理调试记录、培训操作人员并移交资料。'],
            ['开箱检查：核对柜体外观、铭牌、附件，确认运输途中没有损伤。',
             '接线就位：依照接线图接入输入、输出和保护接地，复核线径与相序。',
             '空载试运行：上电后检查设定值、显示和风机转向，确认无报警信息。',
             '分级带载：逐步增加负载，观察%s和%s并记录测试数据。' % (benefit, '保护动作'),
             '验收交接：整理调试记录，完成操作培训并移交随机资料。'])))
    B.append(('h2', '四、%s最关心的验收项' % party))
    B.append(('table', [['验收项', '参考依据']] + spec_rows(ser, n=6)))
    B.append(('h2', '五、交付后怎么保障'))
    B.append(('p', pickv(rng,
        '交付不是结束：随机资料包含接线图、说明书与通讯协议（如适用），后续可提供接线指导、故障排查与备件供应。建议使用方建立巡检记录，按 1–3 个月清洗滤网，每季度检查端子与风机，把%s做在日常。' % benefit,
        '设备到货只是开始：随机文件包括接线图、说明书及适用的通讯协议，后续还能获得接线指导、故障排查和备件支持。使用方最好建立巡检台账，每 1–3 个月清洗滤网、每季度检查端子和风机，让%s体现在日常管理里。' % benefit,
        '交付后服务同样重要：随箱提供接线图、说明书和通讯协议（如适用），并可协助接线指导、故障排查与备件供应。建议把滤网清洗（1–3 个月）、端子与风机检查（每季度）列入巡检计划，持续保障%s。' % benefit)))
    B.append(('h2', '六、常见问题'))
    B.append(('faq', faq_blocks(K, ser, s, rng)))
    B.append(('concl', '一句话总结：这次%s的%s交付，核心是把%s前置确认、把出厂检验做扎实、把现场%s和培训做到位，让设备到现场就能稳定投入测试。' % (scene, kw, metric, onsite)))
    B.append(('links', make_links(K, row, ser, sol)))
    return B


# ---------------------------------------------------------------------------
# 主入口
# ---------------------------------------------------------------------------
GEN = {
    '技术文章': gen_tech,
    '选型指南': gen_select,
    '维护与故障': gen_maint,
    '行业资讯': gen_industry,
    '对比问答': gen_compare,
    '应用案例': gen_case,
    '采购与报价': gen_buy,
    '公司新闻': gen_company,
}



def infer_alt(K, s, title):
    """部分对比模板把对比对象写在模板正文里，未进入 slots；从标题反推，避免文章跑题。"""
    kw = s.get('kw') or ''
    if s.get('alt') and s['alt'] != kw:
        return s['alt']
    if s.get('alt_r') and s['alt_r'] != kw:
        return s['alt_r']
    if s.get('prod2') and s['prod2'] != kw:
        return s['prod2']
    # 1) 先匹配已知对比对象
    for key in sorted(COMPARE_NOTES, key=len, reverse=True):
        if key != kw and key in title:
            return key
    # 2) 再匹配站内产品名（仅限对比类标题，避免误伤）
    if any(x in title for x in ('有什么区别', '有什么不同', '怎么选', '对比', '还是一回事', '区别', '替代', '改选')):
        names = [n for n in SERIES_ALIAS.get(K.sub, {}) if n != kw and len(n) >= 4]
        for name in sorted(names, key=len, reverse=True):
            if name in title and name not in ('变频电源', '400Hz电源', '中频电源', '岸电电源', '船舶岸电'):
                return name
    return ''

def build_article(sub, idx, row):
    K = KBS[sub]
    title = row['title']
    s = dict(row.get('slots') or {})
    s.setdefault('kw', row.get('kw') or K.site['cn'])
    if row['cat'] == '对比问答':
        _alt = infer_alt(K, s, title)
        if _alt:
            s['alt'] = _alt
    seed = zlib.crc32((sub + '|' + title).encode('utf-8'))
    rng = random.Random(seed)
    ser = pick_series(K, s, title, rng)
    sol = pick_solution(K, s, title, ser, rng)
    eff = row['cat']
    # 个别“选型指南”模板实际问的是技术指标（带 tech 且无 metric），按技术文章口径写
    if eff == '选型指南' and s.get('tech') and not s.get('metric') and not s.get('margin'):
        eff = '技术文章'
    row_eff = dict(row, cat=eff) if eff != row['cat'] else row
    intro_core, intro_extra = make_intro(K, row_eff, rng, ser, sol, s)
    fn = GEN.get(eff, gen_tech)
    body = fn(K, row_eff, rng, ser, sol, s, intro_core, intro_extra)
    # 在常见问题之前插入本工况配套核算（数值层降重）
    bi = next((i for i, b in enumerate(body) if isinstance(b, (list, tuple)) and len(b) == 2 and b[0] == 'faq'), None)
    if bi is not None:
        body[bi:bi] = calc_blocks(K, ser, row_eff, rng)
    summary = make_summary(intro_core, intro_extra, s, s.get('kw'))
    return {
        'id': 'n%04d' % (idx + 1),
        'cat': row['cat'],
        'date': DATE,
        'title': title,
        'summary': summary,
        'body': body,
        'bulk': True,
        'kw': s.get('kw') or row['kw'],
        'lt': row.get('lt', ''),
        'series': ser['id'],
    }


def generate(sub, limit=None):
    K = KBS[sub]
    rows = json.loads((NEWS_DIR / ('rows_%s.json' % sub)).read_text(encoding='utf-8'))
    if limit:
        rows = rows[:limit]
    out = []
    for i, r in enumerate(rows):
        out.append(build_article(sub, i, r))
    # 保证 meta description 唯一：重复的摘要追加标题尾缀（标题本身已全局唯一）
    seen = {}
    for a in out:
        sm = a['summary']
        if sm in seen:
            base = sm[:86].rstrip('，；、。 ')
            a['summary'] = (base + '｜' + a['title'])[:140]
        seen[sm] = seen.get(sm, 0) + 1
    outdir = HERE / 'news_bulk'
    outdir.mkdir(exist_ok=True)
    (outdir / ('%s.json' % sub)).write_text(json.dumps(out, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
    return out


def main():
    for sub in ('bianpin', 'zhongpin', 'andian'):
        arts = generate(sub)
        lens = [sum(len(x) for x in ([b[1]] if isinstance(b[1], str) else (b[1] if isinstance(b[1], list) else []))) for a in arts for b in a['body'] if b[0] in ('p', 'concl')]
        cnt = sum(len(a['title']) + len(a['summary']) + sum(len(str(b[1])) for b in a['body']) for a in arts)
        from collections import Counter
        print(sub, len(arts), 'chars≈%.1fM' % (cnt / 1e6), Counter(a['cat'] for a in arts))


if __name__ == '__main__':
    main()