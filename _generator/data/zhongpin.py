# -*- coding: utf-8 -*-
"""400Hz 中频电源站 zhongpin.nhpwr.com —— 航空地面静变电源、军工中频电源。"""

SITE = dict(
    sub='zhongpin', domain='zhongpin.nhpwr.com', cn='400Hz中频电源',
    en_name='400 Hz Medium Frequency Power Supply',
    title='400Hz中频电源_400Hz静变电源_航空地面电源_军工400Hz电源 - 济南能华机电设备有限公司',
    desc='济南能华机电专注400Hz中频电源研发制造：航空地面静变电源、400Hz中频静变电源、机架式400Hz电源、军工中频电源柜，输出115V/200V 400Hz三相四线，容量1–300kVA，静变替代电动发电机组，噪声低、效率高。',
    keywords='400Hz中频电源,400Hz电源,中频电源,400Hz静变电源,航空地面电源,航空静变电源,军用400Hz电源,中频静变电源,400Hz变频电源',
    en_title='400 Hz Medium Frequency Power Supply, Aviation Ground Static Power Supply | NENGHUA POWER',
    en_desc='NENGHUA POWER manufactures 400 Hz medium frequency static power supplies, aviation ground power units, rack-mount 400 Hz sources and military 400 Hz power cabinets: 115/200 V three-phase four-wire, 1–300 kVA.',
    en_keywords='400Hz power supply, 400 Hz static frequency converter, aviation ground power, medium frequency power supply, military 400Hz power supply',
    hero=[
        dict(img='hero/z1.jpg', h1='400Hz 中频静变电源',
             sub='115 V（相）/ 200 V（线）· 400 Hz 三相四线 · 1–300 kVA · 静变替代电动发电机组',
             btns=[('查看产品', '/products/'), ('获取选型方案', '/contact.html')]),
        dict(img='hero/z2.jpg', h1='柜式 · 机架式 · 拖车式 全形态覆盖',
             sub='机库与试验室用立式机柜，停机坪保障用拖车式底盘，航电测试台用 19 英寸机架式',
             btns=[('400Hz中频静变电源', '/products/mf-gd.html'), ('机架式400Hz电源', '/products/mf-rack.html')]),
    ],
    hero_en=[
        dict(img='hero/z1.jpg', h1='400 Hz Medium Frequency Static Power Supply',
             sub='115 V phase / 200 V line · 400 Hz three-phase four-wire · 1–300 kVA · static converter replacing motor-generator sets',
             btns=[('View Products', '/en/products/'), ('Get a Quote', '/en/contact.html')]),
        dict(img='hero/z2.jpg', h1='Cabinet · Rack-mount · Trailer Versions',
             sub='Floor cabinets for hangars and labs, trailer chassis for apron ground support, 19-inch rack units for avionics test benches.',
             btns=[('400 Hz Cabinet Type', '/en/products/mf-gd.html'), ('Rack-mount 400 Hz', '/en/products/mf-rack.html')]),
    ],
    home_about='济南能华机电设备有限公司研发制造 400Hz 中频电源，产品包括 400Hz 中频静变电源、航空地面静变电源、机架式 400Hz 电源与军工中频电源柜。采用 IGBT 逆变与隔离变压器输出，115 V（相）/ 200 V（线）、400 Hz 三相四线，容量 1–300 kVA，可替代传统电动发电机组，用于飞机地面通电、机载设备与航电测试、雷达通信与舰船电子设备供电。',
    home_about_en='Jinan Nenghua Electromechanical Equipment Co., Ltd. manufactures 400 Hz medium frequency power supplies: static frequency converters, aviation ground power units, rack-mount 400 Hz sources and military 400 Hz cabinets. IGBT inverter with isolation transformer, 115 V phase / 200 V line, 400 Hz three-phase four-wire, 1–300 kVA — replacing motor-generator sets for aircraft ground checks, avionics test, radar, communications and naval electronics.',
)

HOME_CATS = [
    dict(id='gd', name='400Hz中频静变电源', en='400 Hz Static Frequency Converter', icon='mf',
         desc='柜式 1–300 kVA，115/200 V 400 Hz 三相四线',
         series=['mf-gd'], hot=['nh-zp-30000', 'nh-zp-90000', 'nh-zp-120000']),
    dict(id='gpu', name='航空地面静变电源', en='Aviation Ground Power Unit', icon='plane',
         desc='拖车/移动式 10–120 kVA，停机坪地面保障',
         series=['mf-gpu'], hot=['nh-zg-30000', 'nh-zg-60000', 'nh-zg-90000']),
    dict(id='rack', name='机架式400Hz电源', en='Rack-mount 400 Hz Power Supply', icon='rack',
         desc='19 英寸 2U/3U/4U，1–10 kVA，航电测试台集成',
         series=['mf-rack'], hot=['nh-zr-1000', 'nh-zr-3000', 'nh-zr-5000']),
    dict(id='mil', name='军工中频电源柜', en='Military 400 Hz Power Cabinet', icon='shield',
         desc='30–180 kVA，多路输出，试验站与阵地供电',
         series=['mf-mil'], hot=['nh-zm-30000', 'nh-zm-60000', 'nh-zm-120000']),
]

CATS = [
    dict(id='gd', name='400Hz中频静变电源', en='Static Frequency Converter', series=['mf-gd']),
    dict(id='gpu', name='航空地面电源', en='Aviation Ground Power', series=['mf-gpu']),
    dict(id='rack', name='机架式400Hz电源', en='Rack-mount 400 Hz', series=['mf-rack']),
    dict(id='mil', name='军工中频电源柜', en='Military 400 Hz Cabinet', series=['mf-mil']),
]

SPEC_COMMON = [
    ('输出频率', '400 Hz（频率稳定度 ≤ 0.01%）'),
    ('输出电压', '115 V（相）/ 200 V（线），三相四线'),
    ('电压稳定度', '≤ ±1%'),
    ('波形失真度', 'THD ≤ 2%（线性负载）'),
]

SERIES = [
    dict(
        id='mf-gd', code='NH-ZP', order=1, cat='gd', banner='mf400',
        name='400Hz中频静变电源', en_name='400 Hz Static Frequency Converter (Cabinet)',
        short='5–300 kVA · 115/200 V 400 Hz · 三相四线 · 立式机柜',
        lead='NH-ZP 系列 400Hz 中频静变电源把三相 380 V/50 Hz 市电变换为 115 V（相）/ 200 V（线）、400 Hz 三相四线中频电源，容量 5–300 kVA，立式机柜结构，用于飞机地面通电、机载设备试验与雷达通信设备供电，静变替代电动发电机组。',
        en_lead='The NH-ZP series 400 Hz static frequency converter converts 380 V/50 Hz mains into 115 V phase / 200 V line, 400 Hz three-phase four-wire power, 5–300 kVA in floor cabinets, for aircraft ground checks, avionics testing and radar/communications supply.',
        body=[
            '主电路为三相整流 + IGBT 逆变 + 输出隔离变压器 + 滤波，输出 400 Hz 正弦波，电压 115 V（相）/ 200 V（线），三相四线制；输出电压与频率可微调，用于模拟机上电源的稳态偏差与瞬态变化。',
            '控制采用 DSP 数字控制，7 英寸触摸屏显示三相电压、三相电流、频率、功率与功率因数，可设定过压、过流、过温保护值与运行时间。',
            '5–120 kVA 为单柜立式结构；180–300 kVA 为多柜并联输出。可选输出电缆盘、航空供电插头、紧急停机按钮与远程启停接口。',
        ],
        en_body=[
            'Three-phase rectifier, IGBT inverter, isolation transformer and filter deliver a 400 Hz sine wave at 115 V phase / 200 V line, three-phase four-wire, with fine voltage and frequency trim.',
            'DSP control with a 7-inch touch screen shows three-phase voltage and current, frequency, power and power factor, and sets over-voltage, over-current and over-temperature limits.',
            '5–120 kVA are single floor cabinets; 180–300 kVA use multi-cabinet parallel output. Cable reels, aircraft plugs, emergency stop and remote start/stop are optional.',
        ],
        features=[
            ('静变替代旋变', '无旋转部件，效率 ≥ 92%，噪声低、维护量小。'),
            ('115/200 V · 400 Hz', '三相四线输出，频率稳定度 ≤ 0.01%。'),
            ('突加负载恢复快', '数字闭环控制，负载突变时电压快速恢复。'),
            ('隔离输出', '输出隔离变压器，适合给机载与精密电子设备供电。'),
            ('触摸屏监测', '三相电压、电流、频率、功率同屏显示。'),
            ('多柜并联', '180–300 kVA 多柜并联，按需扩容。'),
        ],
        specs=[
            ('额定容量', '5 / 10 / 15 / 30 / 50 / 60 / 90 / 120 / 180 / 300 kVA'),
            ('输入电源', '三相 380 V ±10%，50/60 Hz'),
        ] + SPEC_COMMON + [
            ('效率', '≥ 92%'),
            ('冷却方式', '强制风冷'),
            ('结构形式', '立式机柜（5–120 kVA）；多柜并联（180–300 kVA）'),
        ],
        en_specs=[
            ('Capacity', '5 / 10 / 15 / 30 / 50 / 60 / 90 / 120 / 180 / 300 kVA'),
            ('Input', 'Three phase 380 V ±10%, 50/60 Hz'),
            ('Output', '115 V phase / 200 V line, 400 Hz, three-phase four-wire'),
            ('Efficiency', '≥ 92%'),
        ],
        caps=[5, 10, 15, 30, 50, 60, 90, 120, 180, 300], rated_v=200, phase=3,
        photos=[7, 23], cover=7,
        apps=[('飞机地面通电保障', '/solutions/aviation-ground.html'), ('机载设备与航电测试', '/solutions/avionics-test.html'), ('雷达通信与军工装备', '/solutions/defence-radar.html')],
        faq=[
            ('NH-ZP 和普通 50Hz 变频电源有什么区别？', '主电路同源，区别在输出制式：NH-ZP 固定输出 115/200 V、400 Hz 三相四线，面向航空与军工设备；普通变频电源输出 45–400 Hz 可调，面向 50/60 Hz 电器测试。'),
        ],
    ),
    dict(
        id='mf-gpu', code='NH-ZG', order=2, cat='gpu', banner='mf400',
        name='航空地面静变电源', en_name='Aviation Ground Static Power Unit',
        short='10–120 kVA · 拖车/移动式 · 115/200 V 400 Hz · 停机坪保障',
        lead='NH-ZG 系列航空地面静变电源在 NH-ZP 基础上增加拖车式移动底盘、防雨罩、输出电缆盘与航空供电插头，容量 10–120 kVA，用于停机坪、机库外场与野外临时驻点的飞机地面通电保障。',
        en_lead='The NH-ZG aviation ground unit adds a trailer chassis, rain cover, output cable reel and aircraft plug to the NH-ZP platform. 10–120 kVA for apron, flight-line and field ground support.',
        body=[
            '整机安装在四轮拖车底盘上，带牵引杆、驻车制动与防雨罩，可在停机位之间拖行；输出端配电缆盘与航空供电插头，按机型接口选配。',
            '输出 115 V（相）/ 200 V（线）、400 Hz 三相四线，电压频率可微调；具备过流、过压、欠压、过温、短路保护与紧急停机按钮。',
            '可选配输出计量表计、运行小时计与远程控制接口；低温地区可加装机柜加热除湿装置。',
        ],
        en_body=[
            'The unit is mounted on a four-wheel trailer chassis with tow bar, parking brake and rain cover, and fitted with an output cable reel and aircraft plug matched to the aircraft interface.',
            'Output is 115 V phase / 200 V line, 400 Hz three-phase four-wire with fine trim; protection covers over-current, over/under-voltage, over-temperature, short circuit and emergency stop.',
        ],
        features=[
            ('拖车式底盘', '四轮拖车，牵引杆与驻车制动，停机位间灵活转场。'),
            ('防雨罩', '户外停放与雨天作业防护。'),
            ('航空插头与电缆盘', '按机型接口选配输出电缆与插头。'),
            ('紧急停机', '面板与遥控急停按钮。'),
            ('低温适配', '可选机柜加热除湿，适应寒冷地区外场。'),
        ],
        specs=[
            ('额定容量', '10 / 15 / 20 / 30 / 45 / 60 / 90 / 120 kVA'),
            ('输入电源', '三相 380 V ±10%，50/60 Hz'),
        ] + SPEC_COMMON + [
            ('效率', '≥ 91%'),
            ('结构形式', '拖车式移动底盘 + 防雨罩'),
            ('可选配置', '电缆盘、航空插头、计量表计、加热除湿'),
        ],
        en_specs=[
            ('Capacity', '10 / 15 / 20 / 30 / 45 / 60 / 90 / 120 kVA'),
            ('Input', 'Three phase 380 V ±10%, 50/60 Hz'),
            ('Output', '115 V / 200 V, 400 Hz, three-phase four-wire'),
            ('Form', 'Trailer mounted with rain cover'),
        ],
        caps=[10, 15, 20, 30, 45, 60, 90, 120], rated_v=200, phase=3,
        photos=[9, 10], cover=9,
        apps=[('飞机地面通电保障', '/solutions/aviation-ground.html'), ('舰船与船用400Hz供电', '/solutions/naval-marine.html')],
        faq=[
            ('拖车式电源能在雨中工作吗？', '标配防雨罩，可在小雨及一般户外环境下作业；接口与电缆连接处请保持干燥，具体防护条件以技术协议为准。'),
        ],
    ),
    dict(
        id='mf-rack', code='NH-ZR', order=3, cat='rack', banner='prog',
        name='机架式400Hz中频电源', en_name='Rack-mount 400 Hz Power Supply',
        short='1–10 kVA · 19 英寸 2U/3U/4U · 115/200 V 400 Hz',
        lead='NH-ZR 系列机架式 400Hz 中频电源为 19 英寸标准机箱，容量 1–10 kVA，输出 115/200 V、400 Hz 三相四线（或单相），用于航电测试台、机柜集成与实验室 400 Hz 设备供电。',
        en_lead='The NH-ZR rack-mount 400 Hz power supply fits 19-inch racks in 2U/3U/4U, 1–10 kVA, 115/200 V 400 Hz, for avionics test benches, cabinet integration and laboratory 400 Hz equipment.',
        body=[
            '机箱深度适配 600–800 mm 机柜，前后双把手，前面板带液晶屏、旋钮与功能键；输出端子与通讯接口后置。',
            '输出 115 V（相）/ 200 V（线）、400 Hz，可按需微调电压；支持定压定频运行与远程控制，标配 RS485，可选 RS232、LAN。',
            '保护包括过压、过流、过温、短路与输入欠压；前进风后出风，适合多台并排装入同一机柜。',
        ],
        en_body=[
            'The chassis fits 600–800 mm racks with front handles, an LCD, rotary knob and function keys; output terminals and communication ports are at the rear.',
            'Output is 115 V phase / 200 V line at 400 Hz with voltage trim. RS485 is standard; RS232 and LAN are optional.',
        ],
        features=[
            ('19 英寸机架式', '2U / 3U / 4U，适配标准航电测试机柜。'),
            ('115/200 V · 400 Hz', '三相四线输出，可按需微调电压。'),
            ('远程控制', 'RS485 标配，RS232 / LAN 可选。'),
            ('多台并排', '前进风后出风，机柜内多台安装不热堆积。'),
        ],
        specs=[
            ('额定容量', '1 / 2 / 3 / 5 / 8 / 10 kVA'),
            ('输入电源', '单相 220 V ±10%，50/60 Hz'),
        ] + SPEC_COMMON + [
            ('结构形式', '19 英寸机架式 2U / 3U / 4U'),
            ('通讯接口', 'RS485 标配；RS232 / LAN 可选'),
        ],
        en_specs=[
            ('Capacity', '1 / 2 / 3 / 5 / 8 / 10 kVA'),
            ('Input', 'Single phase 220 V ±10%, 50/60 Hz'),
            ('Output', '115 V / 200 V, 400 Hz'),
            ('Form', '19-inch rack mount 2U / 3U / 4U'),
        ],
        caps=[1, 2, 3, 5, 8, 10], rated_v=200, phase=3,
        photos=[22, 24], cover=22,
        apps=[('机载设备与航电测试', '/solutions/avionics-test.html'), ('雷达通信与军工装备', '/solutions/defence-radar.html')],
        faq=[
            ('机架式 400Hz 电源是单相还是三相输出？', '标准机型为三相四线 115/200 V；小容量 1–3 kVA 也可按单相 115 V 输出定制，订货时注明。'),
        ],
    ),
    dict(
        id='mf-mil', code='NH-ZM', order=4, cat='mil', banner='three',
        name='军工中频电源柜', en_name='Military 400 Hz Power Cabinet',
        short='30–180 kVA · 多路输出 · 试验站与阵地供电 · 可定制',
        lead='NH-ZM 系列军工中频电源柜面向试验站、修理厂与阵地保障场景，容量 30–180 kVA，可配置多路独立输出、远程监控与车载/方舱安装，按用户技术要求定制。',
        en_lead='The NH-ZM military 400 Hz power cabinet targets test stations, repair depots and field support: 30–180 kVA, multi-channel outputs, remote monitoring and vehicle/shelter mounting, customised to customer specifications.',
        body=[
            '整机采用模块化功率单元 + 输出配电单元设计，可在一套柜体内配置 2–4 路独立 400 Hz 输出，每路独立设定电压、电流限值与通断。',
            '具备输入过欠压、输出过压过流、过温、短路、接地故障保护与声光告警；可配置远程监控接口，将各路电压、电流、功率与报警状态上传到监控台。',
            '可按使用环境选配防尘防潮、加热除湿、抗振加固与车载安装结构；具体技术指标与接口定义按用户技术要求确认。',
        ],
        en_body=[
            'Modular power units and an output distribution unit allow 2–4 independent 400 Hz outputs in one cabinet, each with its own voltage setting, current limit and switching.',
            'Protection covers input under/over-voltage, output over-voltage and over-current, over-temperature, short circuit and earth fault with audible and visual alarms. Remote monitoring is optional.',
            'Dust and moisture protection, anti-condensation heating, vibration hardening and vehicle mounting are available to order.',
        ],
        features=[
            ('多路独立输出', '一套柜体 2–4 路 400 Hz 输出，独立设定与保护。'),
            ('远程监控', '各路电压、电流、功率与报警状态上传监控台。'),
            ('环境适配', '可选防尘防潮、加热除湿、抗振加固。'),
            ('按需定制', '容量、路数、接口与结构按技术要求确认。'),
        ],
        specs=[
            ('额定容量', '30 / 50 / 60 / 90 / 120 / 180 kVA'),
            ('输入电源', '三相 380 V ±10%，50/60 Hz'),
        ] + SPEC_COMMON + [
            ('输出路数', '1–4 路（可定制）'),
            ('结构形式', '落地柜 / 车载 / 方舱安装（可选）'),
        ],
        en_specs=[
            ('Capacity', '30 / 50 / 60 / 90 / 120 / 180 kVA'),
            ('Input', 'Three phase 380 V ±10%, 50/60 Hz'),
            ('Outputs', '1–4 channels (customisable)'),
            ('Form', 'Floor cabinet / vehicle / shelter mounted'),
        ],
        caps=[30, 50, 60, 90, 120, 180], rated_v=200, phase=3,
        photos=[16, 21], cover=16,
        apps=[('雷达通信与军工装备', '/solutions/defence-radar.html'), ('舰船与船用400Hz供电', '/solutions/naval-marine.html')],
        faq=[
            ('军工中频电源柜能按技术要求定制吗？', '可以。容量、输出路数、电压电流指标、保护逻辑、通讯接口与安装结构均按用户技术要求确认后设计生产。'),
        ],
    ),
]

SERIES_BY_ID = {s['id']: s for s in SERIES}

SOLUTIONS = [
    dict(id='aviation-ground', name='飞机地面通电保障', en_name='Aircraft Ground Power', banner='mf400', icon='plane',
         lead='飞机在停机位、机库与维修厂需要 115/200 V、400 Hz 三相四线地面电源，用于航前航后检查、系统通电、通电排故与地面空调以外的大功率设备供电。',
         en_lead='Aircraft on the apron, in hangars and at repair stations need 115/200 V, 400 Hz three-phase four-wire ground power for pre/post-flight checks, system energisation and troubleshooting.',
         body=['固定机位或机库内用立式机柜（NH-ZP，5–120 kVA），一个机位配置一台；停机坪与外场保障用拖车式航空地面静变电源（NH-ZG，10–120 kVA），带防雨罩、电缆盘与航空插头，按机型接口选配。',
               '容量按同时通电的系统总功率并预留 1.2 倍余量估算：一般航前航后检查 30–60 kVA 即可，整机通电与大型机载系统试验建议 90–180 kVA。'],
         points=[('静变替代旋变', '效率高、噪声低、无旋转磨损。'), ('拖车机动', '停机位之间灵活转场。'), ('115/200 V 400 Hz', '三相四线，电压频率可微调。')],
         series=['mf-gd', 'mf-gpu']),
    dict(id='avionics-test', name='机载设备与航电测试', en_name='Avionics & Airborne Equipment Testing', banner='prog', icon='cpu',
         lead='航电设备、机载计算机、通信导航与仪表在研发、生产与维修时，需要稳定的 400 Hz 电源进行通电测试与故障复现。',
         en_lead='Avionics, airborne computers, communication/navigation and instruments need stable 400 Hz power for energisation tests and fault reproduction during R&D, production and repair.',
         body=['试验台与机柜集成推荐 NH-ZR 机架式 400 Hz 电源（1–10 kVA，19 英寸 2U/3U/4U），可多台并排装入同一测试机柜；功率较大或需要多路独立供电时，选 NH-ZM 军工中频电源柜（30–180 kVA，1–4 路输出）。',
               '需要模拟电压频率波动时，可选支持远程设定与数据读取的机型，通过 RS485 / LAN 接入测试软件。'],
         points=[('机架式集成', '19 英寸标准机箱，装入测试机柜。'), ('多路独立输出', 'NH-ZM 可配 2–4 路，独立设定。'), ('可远程控制', 'RS485 标配，LAN 可选。')],
         series=['mf-rack', 'mf-mil']),
    dict(id='defence-radar', name='雷达通信与军工装备供电', en_name='Radar, Communications & Defence Equipment', banner='three', icon='shield',
         lead='雷达、指挥通信、电子对抗等装备中的 400 Hz 电源部件与整机，需要在地面试验、检修与阵地保障时获得稳定的 400 Hz 供电。',
         en_lead='Radar, command/communications and electronic warfare equipment with 400 Hz power sections need stable 400 Hz supply during ground tests, overhaul and field deployment.',
         body=['试验站与修理厂可选 NH-ZM 军工中频电源柜，一套柜体配置多路 400 Hz 输出，每路独立设定电压、电流限值与通断，并具备声光告警与远程监控接口；车载或方舱使用时可选抗振加固与加热除湿结构。',
               '部件级测试可选 NH-ZR 机架式 400 Hz 电源或 NH-ZP 立式机柜。'],
         points=[('多路输出', '2–4 路独立 400 Hz 输出。'), ('远程监控', '电压、电流、功率与报警上传。'), ('环境适配', '防尘防潮、加热除湿、抗振加固可选。')],
         series=['mf-mil', 'mf-gd', 'mf-rack']),
    dict(id='naval-marine', name='舰船与船用400Hz供电', en_name='Naval & Marine 400 Hz Supply', banner='shore', icon='ship',
         lead='部分舰船与特种船用设备的 400 Hz 用电单元，在码头、船坞与系泊试验时需要岸基 400 Hz 电源。',
         en_lead='400 Hz consumers on naval and special vessels need shore-based 400 Hz supply at quay, in dock and during mooring trials.',
         body=['码头与船坞采用 NH-ZP 立式机柜或 NH-ZG 拖车式电源，输出经隔离变压器与岸电电网隔离；容量按船上 400 Hz 负荷并留 1.2 倍余量，常用 30–120 kVA。',
               '需要同时提供 50/60 Hz 与 400 Hz 供电的试验现场，可把 400 Hz 电源与三相可编程变频电源搭配使用。'],
         points=[('船岸隔离', '隔离变压器输出。'), ('码头部署', '柜式、拖车式按现场选择。'), ('容量 10–120 kVA', '覆盖常见 400 Hz 船上负荷。')],
         series=['mf-gd', 'mf-gpu']),
]

NEWS = [
    dict(id='why-115-200v-400hz', cat='行业资讯', date='2026-12-25',
         title='400Hz中频电源为什么是 115V/200V？航空供电制式的由来',
         summary='飞机用 400 Hz 是为了减小变压器和电机体积重量；115 V 相电压 / 200 V 线电压是国际通行的航空三相四线制式。',
         body=[
             '不少刚接触航空电源的工程师会问：为什么飞机不用我们熟悉的 220 V/50 Hz，而是 115 V、400 Hz？',
             '先看频率。在同样功率下，变压器和电机的铁芯截面积与工作频率成反比——频率提高 8 倍（50 Hz → 400 Hz），同样的磁通所需的铁芯截面可以大幅减小，设备重量随之下降。对重量以克计算的航空器来说，这是决定性的优势。所以航空交流电源采用 400 Hz，比工频高 8 倍。',
             '再看电压。飞机上多采用 115 V 相电压、200 V 线电压的三相四线制（线电压 = 相电压 × √3 ≈ 199 V）。115 V 电压等级既能降低绝缘与击穿风险、提高高空低气压环境下的安全性，又能在同样功率下把电流控制在可接受范围，减小导线截面与重量。',
             '地面保障时，飞机自身的发电机不工作，需要地面电源提供同样的 115/200 V、400 Hz 三相四线电源，这就是 400Hz 中频静变电源与航空地面电源的用途。能华机电 NH-ZP、NH-ZG、NH-ZR、NH-ZM 系列均按此制式设计，容量覆盖 1–300 kVA。',
         ]),
    dict(id='static-vs-motor-generator', cat='技术文章', date='2026-12-21',
         title='400Hz静变电源与电动发电机组：效率、噪声与维护的对比',
         summary='电动发电机组靠旋转发电，静变电源靠 IGBT 逆变。后者效率高、噪声低、频率稳定，维护量小。',
         body=[
             '400Hz 电源有两种技术路线：一是电动发电机组（旋变），市电驱动电动机带动 400 Hz 发电机；二是静变电源，把市电整流为直流，再用 IGBT 逆变出 400 Hz 正弦波。',
             '效率方面，旋变经历“电能—机械能—电能”两次转换，效率一般在 70%–80%；静变电源只有电子变换，整机效率可达 92% 以上，长期通电运行电费差异明显。',
             '噪声与维护方面，旋变有轴承、电刷等旋转磨损件，需要定期保养，运行时噪声较大；静变电源没有旋转部件，噪声主要来自风扇，维护量小。频率稳定度方面，旋变受转速波动影响，静变电源由数字控制，频率稳定度可达 ≤ 0.01%。',
             '启动与动态响应方面，静变电源启动无冲击，负载突变时电压恢复快。选型时如现场已有可用的旋变机组且通电时间短，可继续使用；新建试验室、机库与停机坪保障，建议优先选择静变电源。',
         ]),
    dict(id='gpu-capacity-selection', cat='技术文章', date='2026-12-17',
         title='航空地面静变电源的容量怎么选：按机型与同时通电设备估算',
         summary='航前航后检查 30–60 kVA 即可，整机通电与大系统试验建议 90–180 kVA；容量按同时通电设备总功率乘 1.2 倍余量。',
         body=[
             '航空地面静变电源的容量选小了不够用，选大了浪费投资。比较实用的做法是先列出“同时通电的设备清单”。',
             ('h2', '按使用场景粗估'),
             ('ul', ['航前、航后检查与一般排故：30–60 kVA 可满足多数需求。',
                     '机载系统通电试验、整机通电：建议 90–180 kVA。',
                     '机库内多机位共用或含大功率机载设备：按各机位同时工作总功率核算，或一个机位配置一台。']),
             ('h2', '计算方法'),
             '把同一时刻需要通电的设备额定功率相加，得到总功率（kW）；功率因数按 0.8–0.9 折算为视在功率（kVA）；再乘以 1.2 倍余量，作为选型容量。含感性负载（电机、泵、作动器）的系统，启动电流较大，余量可适当加大。',
             '能华机电 NH-ZG 航空地面静变电源容量 10–120 kVA，NH-ZP 立式机柜 5–300 kVA；如需要多机位集中供电，可选多柜并联方案。',
         ]),
    dict(id='avionics-rack-400hz', cat='行业资讯', date='2026-12-13',
         title='机架式400Hz电源在航电测试台中的应用',
         summary='航电测试台通常集成在 19 英寸机柜里，机架式 400 Hz 电源 1–10 kVA、2U–4U，可多台并排组成多路独立供电。',
         body=[
             '航电设备的研发验证、生产测试与维修检测，大多在 19 英寸标准测试机柜中完成：机柜里装着被测件、信号源、示波器、功率分析仪，也需要一台或几台 400 Hz 电源为被测件供电。',
             '机架式 400 Hz 电源（如能华机电 NH-ZR 系列）高度 2U、3U 或 4U，容量 1–10 kVA，输出 115/200 V、400 Hz；前面板带液晶屏、旋钮与功能键，后部输出端子与通讯接口。多台并排装入同一机柜，可给多个被测件提供相互独立的 400 Hz 电源。',
             '选型时需确认机柜深度（600 mm 或 800 mm）与散热风道：机架式 400 Hz 电源为前进风后出风，机柜前后门应留通风孔或安装风扇盘。需要远程设定与数据读取时，选带 RS485 或 LAN 接口的机型，接入测试软件统一控制。',
             '如果测试台功率超过 15 kVA 或需要多路大电流输出，建议改用立式机柜 NH-ZP 或多路输出的 NH-ZM 军工中频电源柜。',
         ]),
    dict(id='400hz-stability-test', cat='技术文章', date='2026-12-09',
         title='400Hz 电源的电压频率稳定度对机载设备测试的影响',
         summary='机载设备按 115/200 V、400 Hz 设计，供电电压偏差与频率漂移会直接影响测试结论的可重复性。',
         body=[
             '机载电子设备、仪表与作动系统的设计输入是 115/200 V、400 Hz 的稳态供电及其允许偏差范围。测试时如果供电本身电压不稳、频率漂移，测试数据就失去了可比性。',
             '频率偏差会改变变压器、电感与电机的阻抗，影响设备的功耗、发热和响应时间；电压偏差则直接影响稳压电源的输入范围、继电器与接触器的动作可靠性。因此航空地面电源与航电测试电源通常要求电压稳定度 ≤ ±1%、频率稳定度 ≤ 0.01%。',
             '静变电源由数字控制生成 400 Hz 基准，频率稳定度可达 0.01% 量级；输出电压经闭环调节与隔离变压器输出，负载变化时仍能保持稳定。对需要做稳态偏差与瞬态测试的场合，还应关注突加、突卸负载时的电压恢复时间与超调。',
             '能华机电 400 Hz 系列各机型的具体稳定度、THD 与动态指标以随机技术协议为准。',
         ]),
    dict(id='nenghua-400hz-delivery', cat='公司新闻', date='2026-12-04',
         title='能华机电400Hz中频静变电源交付：柜式、机架式与拖车式配套说明',
         summary='400Hz 电源按用途分为柜式、机架式与拖车式三类，交付前确认输出制式、容量、接口与配套件。',
         body=[
             '能华机电 400Hz 中频电源按安装与使用方式分为三类：柜式（NH-ZP，5–300 kVA，机库与试验室）、机架式（NH-ZR，1–10 kVA，航电测试台）与拖车式（NH-ZG，10–120 kVA，停机坪与外场保障）；多路输出与阵地保障可选军工中频电源柜 NH-ZM。',
             '下单前需要确认：输出制式（115/200 V 三相四线，或按需微调的电压范围）、容量、输入电压、安装方式（机柜深度、拖车或固定基础）、输出接口（航空插头型号、电缆长度）以及是否需要 RS485/LAN 通讯与远程急停。',
             '交付内容包括整机、随机文件（说明书、接线图、出厂检验记录、通讯协议）与配套件（电缆盘、插头、防雨罩等按合同）。现场就位后由技术人员指导接线、上电检查与操作培训。技术咨询：0531-68684888。',
         ]),
]

FAQS = [
    ('400Hz 中频电源和普通变频电源有什么区别？', '主电路同源，区别在输出制式：400 Hz 电源输出 115/200 V、400 Hz 三相四线，供航空、军工与特种设备；普通变频电源输出 45–400 Hz 可调，面向 50/60 Hz 电器与工业设备测试。'),
    ('为什么航空要用 400 Hz、115/200 V？', '频率提高 8 倍可使变压器、电机铁芯截面大幅减小、重量下降；115 V 相电压 / 200 V 线电压的三相四线制兼顾了绝缘安全与导线重量，是国际通行的航空供电制式。'),
    ('400Hz 静变电源能替代电动发电机组吗？', '能。静变电源无旋转部件，效率 ≥ 92%、噪声低、频率稳定度 ≤ 0.01%、维护量小，新建试验室、机库与停机坪保障建议优先选用。'),
    ('容量怎么选？', '把同一时刻通电的设备额定功率相加（kW），按功率因数 0.8–0.9 折算为 kVA，再乘 1.2 倍余量。航前航后检查一般 30–60 kVA，整机通电 90–180 kVA。'),
    ('输出是三相还是单相？', '标准机型为三相四线 115 V（相）/ 200 V（线）；小容量机架式（1–3 kVA）可按单相 115 V 输出定制。'),
    ('能模拟机上电源的电压频率波动吗？', '输出电压与频率可微调，用于模拟稳态偏差；需要自动循环与数据记录的场合，可选用带远程控制接口的机型，具体以技术协议为准。'),
    ('拖车式电源适合什么场景？', '停机坪、外场与临时驻点。标配拖车底盘、防雨罩，可选电缆盘、航空插头与低温加热除湿。'),
    ('机架式 400Hz 电源能装进标准机柜吗？', '可以。NH-ZR 为 19 英寸 2U/3U/4U 机箱，适配 600–800 mm 深机柜，前进风后出风。'),
]

ABOUT = dict(
    title='关于能华',
    lead='济南能华机电设备有限公司的 400Hz 中频电源产品线，专注航空地面供电、航电测试与军工装备 400 Hz 供电，产品覆盖柜式、机架式、拖车式与多路军工电源柜。',
    sections=[
        ('400Hz 中频电源产品线', [
            '能华机电在通用变频电源平台之上，针对航空与军工的 115/200 V、400 Hz 供电制式开发了 NH-ZP（柜式静变电源）、NH-ZG（拖车式航空地面电源）、NH-ZR（机架式 400Hz 电源）与 NH-ZM（军工中频电源柜）四条产品线。',
            '全部机型采用三相整流 + IGBT 逆变 + 输出隔离变压器结构，输出 400 Hz 正弦波，频率稳定度 ≤ 0.01%，效率 ≥ 92%，静变替代传统电动发电机组。',
        ]),
        ('典型使用单位', ['机场机务与航线维修', '航空部件维修与检测实验室', '军工电子与雷达通信设备试验站', '舰船码头与修理厂']),
        ('联系方式', []),
    ],
    en_lead='NENGHUA POWER 400 Hz medium frequency power supplies cover aviation ground power, avionics testing and defence 400 Hz supply in cabinet, rack-mount, trailer and multi-channel cabinet versions.',
    en_sections=[
        ('400 Hz Product Line', [
            'Based on its general frequency converter platform, NENGHUA developed the NH-ZP (cabinet static converter), NH-ZG (trailer ground power unit), NH-ZR (rack-mount 400 Hz supply) and NH-ZM (military multi-channel cabinet) for the 115/200 V, 400 Hz standard.',
            'All models use three-phase rectifier, IGBT inverter and isolation output transformer: 400 Hz sine wave, frequency stability ≤ 0.01%, efficiency ≥ 92%.',
        ]),
    ],
)