# -*- coding: utf-8 -*-
"""船舶岸电电源站 andian.nhpwr.com —— 港口岸电变频电源、船用变频电源。"""

SITE = dict(
    sub='andian', domain='andian.nhpwr.com', cn='船舶岸电电源',
    en_name='Ship Shore Power Frequency Converter',
    title='岸电电源_船舶岸电电源_港口岸电变频电源_船用变频电源 - 济南能华机电设备有限公司',
    desc='济南能华机电专注船舶岸电电源：低压岸电变频电源、集装箱式岸电电源、移动式岸电电源与船用变频电源，30–1000 kVA，港口 50 Hz 市电转船舶 60 Hz（或反向），输出 400/440 V 可调，船岸隔离、保护齐全。',
    keywords='岸电电源,船舶岸电,岸电变频电源,港口岸电,船用变频电源,岸电系统,船舶岸电电源,低压岸电,集装箱岸电',
    en_title='Shore Power Frequency Converter for Ships, Port Shore Power Supply | NENGHUA POWER',
    en_desc='NENGHUA POWER manufactures ship shore power frequency converters: low-voltage cabinet units, containerised and mobile shore power stations and marine frequency converters, 30–1000 kVA, 50 Hz port mains to 60 Hz ship supply at 400/440 V.',
    en_keywords='shore power supply, ship shore power, shore power frequency converter, port shore power, marine frequency converter',
    hero=[
        dict(img='hero/a1.jpg', h1='船舶岸电变频电源',
             sub='港口 50 Hz 市电 → 船舶 60 Hz 供电 · 输出 400/440 V 可调 · 30–1000 kVA · 船岸隔离',
             btns=[('查看产品', '/products/'), ('获取选型方案', '/contact.html')]),
        dict(img='hero/a2.jpg', h1='柜式 · 集装箱式 · 移动式 按码头条件部署',
             sub='码头固定机位、改造项目与临时供电，按现场码头条件选择安装形式',
             btns=[('低压岸电变频电源', '/products/shore-lv.html'), ('集装箱式岸电电源', '/products/shore-box.html')]),
    ],
    hero_en=[
        dict(img='hero/a1.jpg', h1='Ship Shore Power Frequency Converters',
             sub='50 Hz port mains → 60 Hz ship supply · 400/440 V adjustable · 30–1000 kVA · ship-to-shore isolation',
             btns=[('View Products', '/en/products/'), ('Get a Quote', '/en/contact.html')]),
        dict(img='hero/a2.jpg', h1='Cabinet · Containerised · Mobile Versions',
             sub='Fixed quay positions, retrofit projects and temporary supply — choose the installation form that fits the berth.',
             btns=[('Low Voltage Shore Converter', '/en/products/shore-lv.html'), ('Containerised Shore Power', '/en/products/shore-box.html')]),
    ],
    home_about='济南能华机电设备有限公司研发制造船舶岸电电源，产品包括低压岸电变频电源、集装箱式岸电电源、移动式岸电电源与船用变频电源。整机把港口 380 V/50 Hz 市电变换为船舶所需的 440 V/60 Hz（或 400 V、50 Hz 制式可设），输出经隔离变压器与港口电网隔离，容量覆盖 30–1000 kVA，用于港口码头、修造船厂坞内供电、内河客滚码头与船舶系泊试验。',
    home_about_en='Jinan Nenghua Electromechanical Equipment Co., Ltd. manufactures ship shore power frequency converters: low-voltage cabinet units, containerised and mobile shore power stations and marine converters. They convert 380 V/50 Hz port mains into the 440 V/60 Hz ship supply (400 V and 50 Hz configurable), isolated from the port grid, from 30 to 1000 kVA.',
)

HOME_CATS = [
    dict(id='lv', name='低压岸电变频电源', en='Low Voltage Shore Converter', icon='ship',
         desc='柜式 30–315 kVA，400/440 V、60 Hz，码头一体柜',
         series=['shore-lv'], hot=['nh-sa-100000', 'nh-sa-200000', 'nh-sa-315000']),
    dict(id='box', name='集装箱式岸电电源', en='Containerised Shore Power', icon='box',
         desc='200–1000 kVA，集装箱机房，改造与新建码头',
         series=['shore-box'], hot=['nh-sb-400000', 'nh-sb-630000', 'nh-sb-800000']),
    dict(id='mob', name='移动式岸电电源', en='Mobile Shore Power', icon='truck',
         desc='50–250 kVA，底盘/拖车式，临时供电与转场',
         series=['shore-mob'], hot=['nh-sc-100000', 'nh-sc-160000', 'nh-sc-250000']),
    dict(id='ship', name='船用变频电源', en='Marine Frequency Converter', icon='motor',
         desc='30–200 kVA，50/60 Hz 双制式，船上与试验用',
         series=['shore-ship'], hot=['nh-sv-50000', 'nh-sv-100000', 'nh-sv-200000']),
]

CATS = [
    dict(id='lv', name='低压岸电变频电源', en='Low Voltage Cabinet', series=['shore-lv']),
    dict(id='box', name='集装箱式岸电电源', en='Containerised', series=['shore-box']),
    dict(id='mob', name='移动式岸电电源', en='Mobile', series=['shore-mob']),
    dict(id='ship', name='船用变频电源', en='Marine Converter', series=['shore-ship']),
]

SPEC_SHORE = [
    ('输出频率', '60 Hz（可按船方要求设为 50 Hz，频率稳定度 ≤ 0.01%）'),
    ('输出电压', '400 V / 440 V 三相四线连续可调'),
    ('电压稳定度', '≤ ±1%'),
    ('波形失真度', 'THD ≤ 3%（线性负载）'),
    ('效率', '≥ 93%'),
]

SERIES = [
    dict(
        id='shore-lv', code='NH-SA', order=1, cat='lv', banner='shore',
        name='低压岸电变频电源', en_name='Low Voltage Shore Power Frequency Converter',
        short='30–315 kVA · 柜式一体机 · 380 V/50 Hz → 440 V/60 Hz',
        lead='NH-SA 系列低压岸电变频电源为柜式一体机，输入三相 380 V/50 Hz，输出三相 400/440 V、60 Hz 连续可调，容量 30–315 kVA，输出经隔离变压器与港口电网隔离，用于中小泊位、内河码头与修造船厂靠泊供电。',
        en_lead='The NH-SA low voltage shore power converter is an integrated cabinet: three-phase 380 V/50 Hz input, 400/440 V at 60 Hz adjustable output, 30–315 kVA, isolated from the port grid by an output transformer — for small berths, inland wharves and shipyard supply.',
        body=[
            '主电路为三相整流 + IGBT 逆变 + 输出隔离变压器 + 滤波，把港口 50 Hz 市电变换为船舶需要的 60 Hz 电源；输出电压 400 V / 440 V 连续可调，可按船方或码头要求设定。',
            '控制采用 DSP 数字控制，触摸屏显示三相电压、电流、频率、功率与功率因数，可设定过流、过压、欠压、过温保护值与软启动时间。',
            '30–160 kVA 为单柜；200–315 kVA 为双柜组合。柜体可按码头防盐雾环境做防腐喷涂，可配船岸连接插头、电缆卷盘与计量表计。',
        ],
        en_body=[
            'Three-phase rectifier, IGBT inverter, isolation transformer and filter convert the 50 Hz port mains to 60 Hz ship power; output is adjustable between 400 V and 440 V.',
            'DSP control with a touch screen displays three-phase voltage and current, frequency and power, and sets over-current, over/under-voltage, over-temperature limits and soft-start time.',
            '30–160 kVA are single cabinets; 200–315 kVA use two cabinets. Anti-corrosion coating, ship-to-shore plugs, cable reels and meters are optional.',
        ],
        features=[
            ('50 Hz → 60 Hz 变频', '港口市电变换为船舶制式，输出电压连续可调。'),
            ('船岸电气隔离', '输出隔离变压器，船体与港口电网电气隔离。'),
            ('软启动', '按设定斜率升压升频，减小对船舶电网的冲击。'),
            ('保护齐全', '过流、过压、欠压、过温、短路、接地保护。'),
            ('防腐柜体', '码头防盐雾环境可选防腐喷涂。'),
            ('码头配套', '船岸插头、电缆卷盘、计量表计可选。'),
        ],
        specs=[
            ('额定容量', '30 / 50 / 100 / 160 / 200 / 250 / 315 kVA'),
            ('输入电源', '三相 380 V ±10%，50 Hz'),
        ] + SPEC_SHORE + [
            ('冷却方式', '强制风冷'),
            ('结构形式', '柜式一体机（30–160 kVA）；双柜组合（200–315 kVA）'),
            ('防护等级', 'IP23（防雨棚下，可选 IP54）'),
        ],
        en_specs=[
            ('Capacity', '30 / 50 / 100 / 160 / 200 / 250 / 315 kVA'),
            ('Input', 'Three phase 380 V ±10%, 50 Hz'),
            ('Output voltage', '400 / 440 V three-phase four-wire, adjustable'),
            ('Output frequency', '60 Hz (50 Hz configurable)'),
            ('Efficiency', '≥ 93%'),
        ],
        caps=[30, 50, 100, 160, 200, 250, 315], rated_v=440, phase=3,
        photos=[26, 12], cover=26,
        apps=[('港口码头岸电', '/solutions/port-quay.html'), ('修造船厂坞内供电', '/solutions/shipyard.html'), ('内河航运与客滚码头', '/solutions/inland-water.html')],
        faq=[
            ('岸电电源输出 400 V 还是 440 V？', '两者都常见：440 V 是国际航行船舶的 60 Hz 系统常用电压，400 V 见于部分欧洲船舶和国内船舶。NH-SA 输出电压 400/440 V 连续可调，按船方要求设定即可。'),
        ],
    ),
    dict(
        id='shore-box', code='NH-SB', order=2, cat='box', banner='shore',
        name='集装箱式岸电电源', en_name='Containerised Shore Power Station',
        short='200–1000 kVA · 集装箱机房 · 改造与新建码头',
        lead='NH-SB 系列集装箱式岸电电源把变频电源、配电、计量、通风散热与消防集成在标准集装箱内，容量 200–1000 kVA，吊装就位、接上电缆即可投运，适合码头岸电改造、新建泊位与需要快速部署的项目。',
        en_lead='The NH-SB containerised shore power station integrates the frequency converter, distribution, metering, ventilation and fire protection in a standard container. 200–1000 kVA, lift into place, connect cables and commission — for quay retrofits, new berths and fast deployment.',
        body=[
            '箱体内按功能分区：变频电源柜组、高压/低压配电、计量与监控、通风散热（空调或强制风冷）、照明与消防。出厂前完成箱内接线与联调，现场只需接入港口电源、输出电缆与通信。',
            '整机由多台 100 kVA 功率柜并联或单台大功率柜组成，容量 200–1000 kVA；具备过流、过压、欠压、过温、短路与接地保护，输出经隔离变压器与港口电网隔离。',
            '箱体外部做防腐涂装与防雨密封，顶部预留吊装吊耳；可按项目配置船岸连接装置、电缆卷盘、计量计费系统与远程监控接口。',
        ],
        en_body=[
            'Inside, the container is zoned for converter cabinets, distribution, metering and monitoring, ventilation (air conditioning or forced air), lighting and fire protection. Internal wiring and commissioning are completed before delivery.',
            'Capacity of 200–1000 kVA is built from parallel 100 kVA power cabinets or a single high power cabinet, with full electrical protection and an isolation output transformer.',
            'The enclosure is corrosion-protected and weather-sealed, with lifting lugs; ship-to-shore connection devices, cable reels, billing meters and remote monitoring are project options.',
        ],
        features=[
            ('集装箱集成', '变频、配电、计量、散热、消防一体化，吊装即用。'),
            ('200–1000 kVA', '多柜并联或大功率柜，按泊位需求配置。'),
            ('快速部署', '出厂前箱内联调，现场接线周期短。'),
            ('防腐防雨', '码头户外环境防腐涂装与密封。'),
            ('计量与监控', '可选计量计费系统与远程监控接口。'),
        ],
        specs=[
            ('额定容量', '200 / 315 / 400 / 500 / 630 / 800 / 1000 kVA'),
            ('输入电源', '三相 380 V / 400 V ±10%，50 Hz'),
        ] + SPEC_SHORE + [
            ('冷却方式', '强制风冷 + 空调（按项目）'),
            ('结构形式', '20 英尺 / 40 英尺标准集装箱'),
            ('防护等级', '箱体 IP54（户外）'),
        ],
        en_specs=[
            ('Capacity', '200 / 315 / 400 / 500 / 630 / 800 / 1000 kVA'),
            ('Input', 'Three phase 380 / 400 V ±10%, 50 Hz'),
            ('Output', '400 / 440 V, 60 Hz, three-phase four-wire'),
            ('Enclosure', '20 ft / 40 ft container, IP54'),
        ],
        caps=[200, 315, 400, 500, 630, 800, 1000], rated_v=440, phase=3,
        photos=[4], cover=4,
        apps=[('港口码头岸电', '/solutions/port-quay.html'), ('内河航运与客滚码头', '/solutions/inland-water.html')],
        faq=[
            ('集装箱式岸电电源需要什么基础？', '需要平整硬化的安装场地或混凝土基础，预留吊装空间与进出线电缆通道；箱体四周留检修通道，具体以基础图为准。'),
        ],
    ),
    dict(
        id='shore-mob', code='NH-SC', order=3, cat='mob', banner='high',
        name='移动式岸电电源', en_name='Mobile Shore Power Unit',
        short='50–250 kVA · 底盘/拖车式 · 临时供电与转场',
        lead='NH-SC 系列移动式岸电电源安装在底盘或拖车上，容量 50–250 kVA，输出 400/440 V、60 Hz，用于临时靠泊、修船转场、应急供电与岸电改造过渡期。',
        en_lead='The NH-SC mobile shore power unit is mounted on a chassis or trailer, 50–250 kVA, 400/440 V at 60 Hz, for temporary berthing, shipyard transfers, emergency supply and transition periods during quay retrofits.',
        body=[
            '底盘采用加厚钢结构，四角设吊点与牵引装置，可在港区内拖行转场；箱体防雨防腐，适应码头户外环境。',
            '输出 400/440 V、60 Hz 连续可调，具备软启动、过流、过压、欠压、过温、短路与接地保护；可配电缆卷盘与船岸连接装置。',
            '50–160 kVA 为单箱体，200–250 kVA 为双箱或拖车加长结构；可与固定式岸电电源配合，作为高峰期补充容量。',
        ],
        en_body=[
            'A reinforced steel chassis with lifting points and tow gear allows movement around the port; the enclosure is weatherproof and corrosion protected.',
            'Output is 400/440 V at 60 Hz adjustable, with soft start and full electrical protection. Cable reels and ship-to-shore connection devices are optional.',
        ],
        features=[
            ('移动转场', '底盘/拖车式，港区内灵活调位。'),
            ('临时供电', '临时靠泊、修船与应急供电。'),
            ('即插即用', '配电缆卷盘与船岸连接装置。'),
            ('容量 50–250 kVA', '单箱体或双箱组合。'),
        ],
        specs=[
            ('额定容量', '50 / 100 / 160 / 200 / 250 kVA'),
            ('输入电源', '三相 380 V ±10%，50 Hz'),
        ] + SPEC_SHORE + [
            ('结构形式', '底盘式 / 拖车式，防雨防腐箱体'),
        ],
        en_specs=[
            ('Capacity', '50 / 100 / 160 / 200 / 250 kVA'),
            ('Input', 'Three phase 380 V ±10%, 50 Hz'),
            ('Output', '400 / 440 V, 60 Hz, three-phase four-wire'),
            ('Form', 'Skid or trailer mounted'),
        ],
        caps=[50, 100, 160, 200, 250], rated_v=440, phase=3,
        photos=[17, 3], cover=17,
        apps=[('修造船厂坞内供电', '/solutions/shipyard.html'), ('港口码头岸电', '/solutions/port-quay.html')],
        faq=[
            ('移动式岸电电源能长期户外使用吗？', '箱体按户外防雨防腐设计，可长期停放于码头；建议加装防雨棚并定期检查密封与接地，具体防护条件以技术协议为准。'),
        ],
    ),
    dict(
        id='shore-ship', code='NH-SV', order=4, cat='ship', banner='single',
        name='船用变频电源', en_name='Marine Frequency Converter',
        short='30–200 kVA · 50/60 Hz 双制式 · 船上与试验用',
        lead='NH-SV 系列船用变频电源为船上设备与船舶试验场景设计：输入 380 V/50 Hz 或 440 V/60 Hz，输出 50 Hz 或 60 Hz 可设，容量 30–200 kVA，可用于改装船舶的制式转换、舾装试验与系泊试验供电。',
        en_lead='The NH-SV marine frequency converter is designed for on-board equipment and ship trials: 380 V/50 Hz or 440 V/60 Hz input, 50 Hz or 60 Hz output, 30–200 kVA, for standard conversion on converted vessels, outfitting and mooring trials.',
        body=[
            '部分船舶经过改装或从不同地区购置后，船上电网制式与航行区域电网不一致；舾装、系泊与系泊试验阶段也需要可调制的 50/60 Hz 电源。NH-SV 输出频率 50/60 Hz 可设，输出电压连续可调。',
            '主电路为三相整流 + IGBT 逆变 + 隔离变压器，具备软启动、过流、过压、欠压、过温、短路与接地保护；可按船上安装条件定制柜体尺寸、进出线方向与冷却方式。',
            '30–100 kVA 为单柜，150–200 kVA 为双柜；可选防潮防盐雾处理与船用接插件。',
        ],
        en_body=[
            'Some vessels after conversion, or bought from another region, have a different on-board standard; outfitting and mooring trials also need adjustable 50/60 Hz supply. The NH-SV output frequency is selectable 50/60 Hz with adjustable voltage.',
            'Three-phase rectifier, IGBT inverter and isolation transformer, with soft start and full protection. Enclosure dimensions, cable entry and cooling can be customised to the ship.',
        ],
        features=[
            ('50/60 Hz 可设', '按船舶制式设定输出频率。'),
            ('电压连续可调', '400/440 V 范围内按需设定。'),
            ('船用定制', '柜体尺寸、进出线方向、防潮防盐雾可选。'),
            ('隔离输出', '隔离变压器输出，保障船舶电网安全。'),
        ],
        specs=[
            ('额定容量', '30 / 50 / 80 / 100 / 150 / 200 kVA'),
            ('输入电源', '三相 380 V/50 Hz 或 440 V/60 Hz（订货注明）'),
            ('输出电压', '400 V / 440 V 三相四线连续可调'),
            ('输出频率', '50 Hz / 60 Hz 可设'),
            ('电压稳定度', '≤ ±1%'),
            ('效率', '≥ 92%'),
            ('结构形式', '柜式（单柜 / 双柜）'),
        ],
        en_specs=[
            ('Capacity', '30 / 50 / 80 / 100 / 150 / 200 kVA'),
            ('Input', 'Three phase 380 V/50 Hz or 440 V/60 Hz'),
            ('Output', '400 / 440 V, 50 Hz or 60 Hz selectable'),
            ('Efficiency', '≥ 92%'),
        ],
        caps=[30, 50, 80, 100, 150, 200], rated_v=440, phase=3,
        photos=[20, 19], cover=20,
        apps=[('船舶系泊与舾装试验', '/solutions/ship-test.html'), ('修造船厂坞内供电', '/solutions/shipyard.html')],
        faq=[
            ('船用变频电源能装在船上吗？', '可以按船用条件定制柜体、防潮防盐雾处理与接插件；船级认证要求请在订货时说明，以技术协议为准。'),
        ],
    ),
]

SERIES_BY_ID = {s['id']: s for s in SERIES}

SOLUTIONS = [
    dict(id='port-quay', name='港口码头岸电', en_name='Port Berth Shore Power', banner='shore', icon='ship',
         lead='集装箱码头、散货码头与客运码头的靠泊船舶，可用岸电电源替代辅机发电，降低泊位区油耗、噪声与排放。',
         en_lead='Container, bulk and passenger terminals can replace auxiliary generator running with shore power, cutting fuel use, noise and emissions at the berth.',
         body=['码头岸电系统由岸电电源、船岸连接装置（插座箱/插头、电缆卷盘）、计量与监控组成。岸电电源把港口 50 Hz 电网变换为船舶 60 Hz 制式，输出 400/440 V 三相四线。',
               '永久泊位选柜式（NH-SA，30–315 kVA）或集装箱式（NH-SB，200–1000 kVA）；改造过渡期或临时泊位选移动式（NH-SC，50–250 kVA）。容量按船舶辅机负荷与同时靠泊船舶数量确定。'],
         points=[('按泊位配置', '柜式 / 集装箱式 / 移动式按泊位条件选。'), ('船岸隔离', '隔离变压器输出，保障安全。'), ('计量与监控', '可选计量表计与远程监控。')],
         series=['shore-lv', 'shore-box', 'shore-mob']),
    dict(id='shipyard', name='修造船厂坞内供电', en_name='Shipyard Dock & Outfitting Supply', banner='high', icon='factory',
         lead='修造船厂的坞内、舾装码头与系泊试验需要给船舶提供 60 Hz 或 50 Hz 的岸基电源，检修与试验期间负荷变化大。',
         en_lead='Shipyards, outfitting quays and mooring trials need shore-based 60 Hz or 50 Hz supply for vessels under repair or construction, with varying load.',
         body=['船厂常用 440 V/60 Hz 或 380 V/50 Hz，按船型与建造合同确定。移动式岸电电源（NH-SC）可在坞边、舾装码头之间转场；固定机位用柜式（NH-SA）或集装箱式（NH-SB）。',
               '系泊与舾装试验需要按试验大纲调压调频时，可搭配船用变频电源（NH-SV，50/60 Hz 可设、电压连续可调）。'],
         points=[('灵活转场', '移动式电源跟随工位。'), ('双制式', 'NH-SV 50/60 Hz 可设。'), ('抗负荷冲击', '软启动与多重保护。')],
         series=['shore-mob', 'shore-lv', 'shore-ship']),
    dict(id='inland-water', name='内河航运与客滚码头', en_name='Inland Waterway & Ro-Ro Terminals', banner='shore', icon='anchor',
         lead='内河船舶、客滚船与渡轮靠泊频次高、单船负荷相对较小，适合配置 30–200 kVA 的岸电电源。',
         en_lead='Inland vessels, ro-ro and ferry traffic berth frequently with moderate demand — 30–200 kVA shore converters fit well.',
         body=['内河与沿海中小船舶多为 380 V/50 Hz 或 440 V/60 Hz，单船辅机负荷常见在几十千瓦到两百千瓦之间。单泊位可选 NH-SA 30–160 kVA 柜式一体机，多泊位可集中配置集装箱式或分区配置移动式。',
               '输出电压 400/440 V 连续可调、频率 60 Hz（或 50 Hz），可适配不同船型；配船岸插头与电缆卷盘后，船员自行插接即可使用。'],
         points=[('小容量多泊位', '30–160 kVA 一体柜，单泊位一台。'), ('多船型适配', '输出电压可调，50/60 Hz 可选。'), ('操作简单', '船岸插头 + 电缆卷盘，插接即用。')],
         series=['shore-lv', 'shore-mob']),
    dict(id='ship-test', name='船舶系泊与舾装试验', en_name='Mooring & Outfitting Trials', banner='model', icon='flask',
         lead='船舶系泊试验、舾装调试与设备通电检查阶段，需要岸基提供可调电压频率的电源，验证船上各系统的运行状态。',
         en_lead='Mooring trials, outfitting commissioning and equipment energisation need adjustable shore supply to verify on-board systems.',
         body=['试验大纲通常要求在不同电压、频率下检查电机、泵组、风机、空调与导航设备的运行电流、温升与转向。NH-SV 船用变频电源输出 50/60 Hz 可设、400/440 V 连续可调，可满足调压调频试验的供电需求。',
               '需要更大容量的整船负荷试验时，可选 NH-SA 柜式岸电电源或 NH-SB 集装箱式岸电电源；试验过程中可通过仪表或通讯接口记录电压、电流、频率。'],
         points=[('调压调频', '50/60 Hz 可设，电压连续可调。'), ('试验记录', '仪表显示或通讯接口读取数据。'), ('容量可扩', '柜式 / 集装箱式按整船负荷配置。')],
         series=['shore-ship', 'shore-lv']),
]

NEWS = [
    dict(id='what-is-shore-power', cat='行业资讯', date='2026-12-23',
         title='岸电电源是什么？一文了解船舶岸电系统的组成',
         summary='岸电系统由岸侧电源、船岸连接装置、船舶受电装置与计量监控组成；岸电电源负责把港口电网变换成船舶制式。',
         body=[
             '船舶靠港后，辅机（柴油发电机组）需要持续运行，为照明、空调、冷藏、通信等供电。岸电系统把港口电网的电送到船上，让船舶停用辅机，这就是“靠港船舶岸电”。',
             '一套岸电系统通常包含四部分：一是岸侧电源，包括变压器、开关柜与岸电电源（变频电源或变压装置）；二是船岸连接装置，如码头插座箱、电缆卷盘与船岸插头；三是船舶受电装置，包括船载电缆、受电柜与并网装置；四是计量与监控系统。',
             '其中“岸电电源”是核心设备。国际航行船舶普遍采用 440 V/60 Hz 三相四线制，而我国港口电网是 380 V/50 Hz，需要通过岸电变频电源完成 50 Hz → 60 Hz 的频率变换并稳定输出电压；对本来就是 50 Hz 的船舶，则只需变压或稳压。',
             '能华机电 NH-SA 低压岸电变频电源、NH-SB 集装箱式岸电电源、NH-SC 移动式岸电电源与 NH-SV 船用变频电源，覆盖 30–1000 kVA，可按泊位条件选型配置。',
         ]),
    dict(id='how-50hz-feeds-60hz-ship', cat='技术文章', date='2026-12-19',
         title='50Hz 港口电网怎么给 60Hz 船舶供电：岸电变频电源的工作原理',
         summary='岸电变频电源采用整流—直流母线—IGBT 逆变—隔离变压器输出的结构，把 50 Hz 变成 60 Hz 并稳定电压。',
         body=[
             '岸电变频电源的本质是一台输出制式可设定的大功率变频电源。主电路分四步：',
             ('ul', ['整流：把港口三相 380 V/50 Hz 交流电整流为直流。',
                     '直流母线：电容组平滑直流电压，为逆变提供稳定输入。',
                     '逆变：IGBT 全桥按 60 Hz 正弦脉宽调制输出，频率由控制程序决定。',
                     '隔离与滤波：经输出隔离变压器与滤波器，输出 400/440 V、60 Hz 三相四线正弦波。']),
             '输出端的隔离变压器有两个作用：一是把船舶电网与港口电网电气隔离，船体电位与港口接地系统分开，提高船岸连接安全性；二是把逆变电压变换到船舶所需的 400 V 或 440 V。',
             '控制方面，DSP 实时采样输出电压和电流，与设定值比较后调整调制比，保持电压稳定；软启动功能让输出电压、频率按设定斜率上升，避免给船舶电网带来冲击。',
             '与“变频器 + 升压变压器”的拼装方案相比，一体化岸电变频电源在保护逻辑、软启动、船岸隔离与计量接口上更完整，现场接线与调试也更简单。',
         ]),
    dict(id='shore-capacity-selection', cat='技术文章', date='2026-12-15',
         title='岸电电源容量怎么选：按船舶辅机负荷估算',
         summary='容量按船舶辅机负荷与同时靠泊船舶数确定；内河中小船舶 30–160 kVA，较大船舶 200–500 kVA，多泊位集中供电可达 1000 kVA。',
         body=[
             '岸电电源容量选小了带不动船上空调、冷藏等负荷，选大了投资与配电成本上升。选型前需要弄清三个问题：靠泊的是什么船、船上辅机多大、同一时间有几条船接岸电。',
             ('h2', '按船舶类型粗估'),
             ('ul', ['内河货船、渡轮、客船：常见辅机负荷几十千瓦，可选 30–160 kVA。',
                     '沿海中小货船、渔船：50–250 kVA。',
                     '大型货船、集装箱船、客滚船：200–500 kVA 或更大，多采用集装箱式集中供电。']),
             ('h2', '计算与余量'),
             '船舶辅机铭牌功率（kW）按功率因数 0.8–0.9 折算为 kVA，再乘 1.1–1.2 倍余量。若一个泊位可能停靠不同船型，按最大船型配置；多个泊位可每泊位独立配置，或集中配置大容量电源加分区配电。',
             '另外要确认船方制式（440 V/60 Hz 还是 400 V/60 Hz、是否 50 Hz）与船岸连接装置接口，能华机电可选配船岸插头与电缆卷盘。具体容量以现场负荷清单与技术协议为准。',
         ]),
    dict(id='lv-vs-hv-shore', cat='行业资讯', date='2026-12-11',
         title='低压岸电与高压岸电的区别，以及中小码头的改造路径',
         summary='低压岸电常用 380/400 V，适用于中小船舶；高压岸电用于大型船舶大容量供电。中小码头可按泊位负荷选择低压柜式、移动式或集装箱式方案。',
         body=[
             '岸电按送电电压常分为低压岸电与高压岸电。低压岸电从港口低压（380 V/400 V）配电取电，经岸电电源变换后送至船舶，适用于辅机负荷较小的内河船、沿海中小船舶和部分客滚船。',
             '高压岸电则从港口高压（如 6 kV、10 kV）取电，经变压变频后送至船舶高压受电装置，适用于大型集装箱船、邮轮等大容量船舶。高压岸电涉及高压配电、变压与船岸高压连接，系统复杂、投资大。',
             '对中小码头，比较现实的改造路径是：先统计靠泊船型与辅机负荷，单泊位负荷 200 kVA 以内选低压柜式岸电变频电源（NH-SA）；负荷更大或需要集中供电时选集装箱式（NH-SB）；施工过渡期或临时泊位先用移动式（NH-SC）。',
             '改造时要同步考虑船岸连接装置（插座箱、电缆卷盘、插头）的安装位置、船舶受电装置改造情况以及计量计费方式，建议由岸侧与船侧共同确认接口后进行。',
         ]),
    dict(id='container-shore-deploy', cat='技术文章', date='2026-12-07',
         title='集装箱式岸电电源在码头改造中的部署要点',
         summary='集装箱式把变频、配电、计量、散热与消防集成到一个箱体，现场只需基础、电缆与接地；部署前确认放置位置、吊装通道与进出线路径。',
         body=[
             '集装箱式岸电电源（如 NH-SB 系列，200–1000 kVA）把变频电源柜组、配电、计量、通风散热与消防集成到标准 20 或 40 英尺箱体中，出厂前完成箱内接线与联调，现场工作量小、工期短。',
             ('h2', '部署前要确认的五件事'),
             ('ul', ['场地与基础：硬化平整场地或混凝土基础，能承受箱体重量，四周留检修通道。',
                     '吊装与运输：确认吊车进场路线与吊装空间，箱体顶部预留吊耳。',
                     '进出线：港口电源进线位置与容量、输出电缆至岸电插座箱的走向与长度。',
                     '散热：箱内空调或风机的排风方向，避免朝向船舶靠泊作业区。',
                     '防护与接地：码头户外防盐雾防腐涂装，箱体与港口接地系统可靠连接。']),
             '部署完成后先空载检查箱内风机、空调与保护动作，再带载核对输出电压、频率与相序，最后与船岸连接装置联调。',
         ]),
    dict(id='nenghua-shore-delivery', cat='公司新闻', date='2026-12-03',
         title='能华机电岸电电源交付说明：从泊位勘测到并船调试',
         summary='岸电电源交付包括泊位负荷确认、方案与接口确认、生产联调、现场就位接线与并船调试五个阶段。',
         body=[
             '能华机电船舶岸电电源（NH-SA / NH-SB / NH-SC / NH-SV）按泊位实际情况配置，交付流程分为五个阶段。',
             ('ul', ['泊位勘测：确认靠泊船型、辅机负荷、船方制式（电压频率）、泊位数与码头安装条件。',
                     '方案与接口确认：确定容量、结构形式（柜式/集装箱/移动式）、船岸连接装置、计量与监控方式。',
                     '生产与箱内联调：完成装配、老化与出厂检验，集装箱式在厂内完成箱内接线联调。',
                     '现场就位与接线：基础检查、吊装或拖运就位、接入港口电源与输出电缆、接地检查。',
                     '并船调试：核对输出电压、频率、相序，带载试运行并做保护动作试验，培训码头操作人员。']),
             '技术咨询：0531-68684888，济南市高新区联合财富广场1号楼1506。',
         ]),
]

FAQS = [
    ('岸电电源和普通变频电源有什么区别？', '电路原理相同，岸电电源按船舶制式（多为 440 V/60 Hz 三相四线）设计，强调船岸隔离、防盐雾防雨与码头安装条件，容量多在 30–1000 kVA。'),
    ('为什么船舶需要 60 Hz，而我国电网是 50 Hz？', '国际航行船舶普遍采用 460/440 V、60 Hz 三相四线制；我国港口电网为 380 V/50 Hz。频率不符会导致电机转速下降、泵与压缩机出力不足，需要岸电变频电源转换。'),
    ('岸电电源容量怎么选？', '按船舶辅机负荷（kW）÷ 功率因数 0.8–0.9 折算 kVA，再乘 1.1–1.2 倍余量；内河中小船舶常见 30–160 kVA，较大船舶 200–500 kVA。'),
    ('输出电压是 400 V 还是 440 V？', '可按船方要求设定，NH-SA / NH-SB / NH-SC 输出 400/440 V 连续可调，频率 60 Hz（50 Hz 可设）。'),
    ('船岸之间需要电气隔离吗？', '需要。岸电电源输出经隔离变压器与港口电网隔离，船体电位与港口接地系统分开，可提高船岸连接时的人员与设备安全。'),
    ('集装箱式岸电电源需要什么安装条件？', '硬化平整场地或混凝土基础、吊装空间、进出线电缆通道与检修通道；箱体户外 IP54，防盐雾防腐涂装。'),
    ('移动式岸电电源适合什么场景？', '临时靠泊、修船转场、应急供电与岸电改造过渡期；底盘/拖车式，配电缆卷盘与船岸连接装置。'),
    ('岸电电源交付周期和调试怎么安排？', '常规容量在方案与接口确认后安排生产，集装箱式在厂内完成联调；现场就位后由技术人员指导接线并做并船调试与操作培训。交期请致电 0531-68684888 咨询。'),
]

ABOUT = dict(
    title='关于能华',
    lead='济南能华机电设备有限公司的船舶岸电电源产品线，覆盖低压岸电变频电源、集装箱式岸电电源、移动式岸电电源与船用变频电源，容量 30–1000 kVA，服务港口码头、修造船厂与内河航运。',
    sections=[
        ('岸电电源产品线', [
            '能华机电在通用变频电源平台之上，针对靠港船舶 440 V/60 Hz 与 380 V/50 Hz 两种制式开发了 NH-SA（低压柜式）、NH-SB（集装箱式）、NH-SC（移动式）与 NH-SV（船用）四条产品线。',
            '整机采用三相整流 + IGBT 逆变 + 输出隔离变压器结构，输出电压 400/440 V 连续可调、频率 60 Hz（50 Hz 可设），具备软启动与过流、过压、欠压、过温、短路、接地保护。',
        ]),
        ('适用场景', ['港口码头靠泊船舶供电', '修造船厂坞内与舾装码头供电', '内河航运与客滚码头', '船舶系泊与舾装试验']),
        ('联系方式', []),
    ],
    en_lead='NENGHUA POWER shore power product line covers low voltage cabinet, containerised, mobile and marine frequency converters, 30–1000 kVA, for ports, shipyards and inland waterways.',
    en_sections=[
        ('Shore Power Product Line', [
            'Based on its general frequency converter platform, NENGHUA developed the NH-SA (low voltage cabinet), NH-SB (containerised), NH-SC (mobile) and NH-SV (marine) series for 440 V/60 Hz and 380 V/50 Hz ship standards.',
            'All units use three-phase rectifier, IGBT inverter and isolation output transformer: 400/440 V adjustable at 60 Hz (50 Hz configurable), with soft start and full electrical protection.',
        ]),
    ],
)