# -*- coding: utf-8 -*-
"""变频电源主站 —— FAQ 与关于能华。"""

FAQS = [
    ('选型与参数', '变频电源和变频器有什么区别？',
     '变频器用于驱动电机调速，输出是 PWM 脉冲波；变频电源用于模拟电网、给设备测试供电，输出是低失真的正弦波，电压和频率可独立连续调节，电压稳定度 ≤ ±0.5%、频率稳定度 ≤ 0.01%。'),
    ('选型与参数', '变频电源能输出哪些电压和频率？',
     '单相系列输出 0–300 V（0–150 V / 0–300 V 两档），三相系列输出 0–520 V 线电压，大功率柜式可到 690 V；频率 45–400 Hz 连续可调，可编程系列扩展到 45–500 Hz。400 Hz 中频静变电源输出 115 V（相）/ 200 V（线）、400 Hz。'),
    ('选型与参数', '变频电源能模拟美国、日本的电网吗？',
     '可以。单相可编程系列内置 110 V/60 Hz、120 V/60 Hz、100 V/50 Hz、100 V/60 Hz、220 V/50 Hz、230 V/50 Hz、240 V/50 Hz 等预置，触摸屏一键切换；三相系列可预置 208 V/60 Hz、380 V/50 Hz、400 V/50 Hz、440 V/60 Hz、480 V/60 Hz 等规格。'),
    ('选型与参数', '单相变频电源和三相变频电源怎么选？',
     '按负载相数选：单相电器、仪器选 NH-SP / NH-SD（0.5–30 kVA）；三相电机、三相整机、整线老化选 NH-TP / NH-TR（3–500 kVA）。三相四线输出的机型也可给单相负载供电，但应尽量保持三相平衡。'),
    ('选型与参数', '变频电源的容量（kVA）怎么计算？',
     '单相：容量(kVA) = 电压(V) × 最大电流(A) ÷ 1000；三相：容量(kVA) = 1.732 × 线电压(V) × 线电流(A) ÷ 1000。电机等感性负载启动电流为额定电流的 3–7 倍，建议按额定功率的 1.5–2 倍选容量，并预留 10%–20% 余量。'),
    ('选型与参数', '变频电源可以带电机、变压器等感性负载吗？',
     '可以，但需按感性负载留足容量余量并启用软启动；变压器空载时冲击电流较大，建议容量按额定功率的 2 倍以上配置。容性负载（如大容量滤波电容）请提前说明，以便调整输出滤波与保护参数。'),
    ('选型与参数', '400Hz 电源和普通 50Hz 变频电源有什么区别？',
     '主电路原理相同，区别在输出制式：400 Hz 中频静变电源输出 115/200 V、400 Hz 三相四线，供航空、军工和特种设备使用；普通变频电源输出 45–400 Hz 可调，面向 50/60 Hz 电器与工业设备测试。'),
    ('使用与维护', '变频电源输出的是纯正弦波吗？',
     '是。输出经 SPWM 逆变与滤波（大功率机型含隔离变压器）后为正弦波，线性负载下 THD ≤ 2%–3%。'),
    ('使用与维护', '变频电源的输出和市电隔离吗？',
     '输出端经隔离变压器与输入电网电气隔离，既能减小电网干扰对被测设备的影响，也提高了操作安全性。'),
    ('使用与维护', '变频电源需要接地吗？',
     '必须可靠接地。请按随机接线图连接 PE 保护接地线，接地电阻符合当地电气规范；大功率机型的输出中性线与保护地请按说明书要求处理。'),
    ('使用与维护', '变频电源日常需要哪些维护？',
     '每 1–3 个月清洗或更换进风滤网，检查风机运行与积灰；定期检查输入输出端子与铜排螺栓是否松动、有无发热氧化；保持环境温度 −10～45 ℃、通风良好、无凝露。'),
    ('使用与维护', '出现报警怎么处理？',
     '过流/过载先核对负载是否超容量、有无短路堵转；过温检查滤网、风扇与进出风道；过压/欠压检查输入电网电压与接线。排除故障后复位；涉及功率模块与控制板的检修请联系厂家技术支持 0531-68684888。'),
    ('价格与交期', '变频电源价格怎么确定？需要提供哪些信息？',
     '价格由容量、输入输出电压频率范围、冷却方式、结构形式与通讯配置决定。请提供：负载类型与功率、所需电压与频率范围、使用环境、是否需要通讯接口，我们会在一个工作日内给出选型建议与报价。'),
    ('价格与交期', '变频电源的交期一般多久？',
     '常规规格以合同约定为准；非标电压、频率、结构或带通讯定制的机型需在方案确认后安排生产。具体交期请致电 0531-68684888 咨询。'),
    ('价格与交期', '支持非标定制吗？',
     '支持。可按工况定制输出电压范围、频率范围、容量、柜体尺寸与颜色、进出口方向、通讯协议与接口、拖车或集装箱式结构等。'),
    ('定制与通讯', '变频电源有哪些通讯接口？能接自动化测试系统吗？',
     '标配 RS485（Modbus-RTU），可选 RS232、LAN（Modbus-TCP / SCPI）、USB、模拟量与干接点。上位机可远程设定电压频率、读取实时电压电流与报警记录，随机附带通讯协议文档。'),
    ('定制与通讯', '能提供英文资料和出口包装吗？',
     '可以。可提供英文说明书、英文铭牌与出口木箱包装；产品支持 220 V/380 V 等不同输入电压制式，具体请与销售确认。'),
]

ABOUT = dict(
    title='关于能华',
    lead='济南能华机电设备有限公司是一家专注交流变频电源与特种电源的研发制造企业，产品覆盖单相、三相、大功率、可编程、机架式、400 Hz 中频与船舶岸电七大方向，服务出口电器测试、电机变压器试验、航空军工地面供电、船舶岸电与实验室精密供电等场景。',
    sections=[
        ('公司简介', [
            '济南能华机电设备有限公司位于山东省济南市高新区联合财富广场1号楼1506。公司围绕“把电网变得可控”这一件事，研发制造变频电源、稳压稳频电源与特种交流电源，功率覆盖 0.5 kVA 至 2000 kVA。',
            '产品线包括：NH-SP 单相可编程变频电源、NH-SD 单相智能变频电源、NH-TP 三相智能变频电源、NH-TR 三相可编程变频电源、NH-PR 机架式可编程交流电源、NH-HP 大功率柜式变频电源、NH-HM 模块化并联变频电源、NH-MF 400 Hz 中频静变电源与 NH-SH 船舶岸电变频电源。',
            '所有机型均采用 AC-DC-AC 变换与 SPWM 正弦脉宽调制，输出经隔离变压器与电网隔离，电压、频率连续可调，可模拟世界各国家和地区电网，也可按工况定制电压、频率、容量、结构与通讯接口。',
        ]),
        ('我们坚持的三件事', [
            '按工况选型：不按铭牌功率简单对应，而是结合负载类型、最大电流、启动冲击与环境条件核算容量与余量。',
            '把参数讲清楚：样本与合同中明确输出电压范围、频率范围、稳定度、THD、效率与保护配置，交付前逐项核对。',
            '交付后有人管：随机提供接线图、说明书与通讯协议；出现报警或故障可电话指导排查，必要时安排现场服务。',
        ]),
        ('服务流程', ['需求沟通', '工况评估', '方案报价', '生产装配', '老化测试', '出厂检验', '交付调试']),
        ('联系方式', []),
    ],
    en_lead='Jinan Nenghua Electromechanical Equipment Co., Ltd. designs and manufactures AC variable frequency power supplies and special AC sources from 0.5 kVA to 2000 kVA: single phase, three phase, high power, programmable, rack-mount, 400 Hz medium frequency and shore power converters.',
    en_sections=[
        ('Company Profile', [
            'Jinan Nenghua Electromechanical Equipment Co., Ltd. is located at Room 1506, Building 1, Lianhe Caifu Plaza, High-tech Zone, Jinan, Shandong, China. The company focuses on one thing — making the mains grid controllable — and manufactures frequency converters and regulated AC power sources from 0.5 kVA to 2000 kVA.',
            'The range includes the NH-SP single-phase programmable, NH-SD single-phase intelligent, NH-TP three-phase intelligent, NH-TR three-phase programmable, NH-PR rack-mount programmable, NH-HP high power cabinet, NH-HM modular parallel, NH-MF 400 Hz static frequency converter and NH-SH shore power converter.',
            'All models use AC-DC-AC conversion and SPWM modulation with an isolation output transformer. Voltage and frequency are continuously adjustable to emulate grids worldwide, and voltage, frequency, capacity, enclosure and interfaces can be customised.',
        ]),
    ],
)