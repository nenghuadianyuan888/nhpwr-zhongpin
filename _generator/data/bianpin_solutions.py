# -*- coding: utf-8 -*-
"""变频电源主站 —— 8 个行业解决方案。"""

SOLUTIONS = [
    dict(
        id='export-test', name='出口电器全球电网模拟测试', en_name='Global Grid Simulation for Export Appliances',
        banner='solutions', icon='plug',
        lead='出口到美国、加拿大、日本、韩国、欧洲、澳洲、中东等地的电器，需要按当地电压与频率做型式试验与出厂检验。变频电源可以在一台设备上输出各国电网规格，替代多台调压器与变频机组。',
        en_lead='Appliances exported to North America, Japan, Korea, Europe, Australia or the Middle East must be type-tested at local voltage and frequency. One frequency converter reproduces every grid standard, replacing voltage regulators and motor-generator sets.',
        body=[
            '常见出口电网包括：美国/加拿大 120 V/60 Hz（240 V 为双火线），日本 100 V/50 Hz 或 100 V/60 Hz，韩国 220 V/60 Hz，欧洲/澳洲 230 V/50 Hz，英国 240 V/50 Hz，中东部分国家 127 V/60 Hz、220–240 V/50 Hz。用 NH-SP 单相可编程变频电源可以把这些规格预置为 10 组以上组合，检测员在触摸屏上点选即可切换。',
            '整套出口测试通常包含：额定电压下的输入功率与温升测试、±10% 电压波动试验、50/60 Hz 频率切换试验、低压启动与过压运行试验。NH-SP 支持 0–300 V 缓升缓降和 45–500 Hz 连续可调，配合程控序列可以自动完成上述循环。',
            '对于整机功率较大的空调、冰洗、厨电和电动工具，建议用 NH-TP 三相智能变频电源（三相四线 0–520 V）；认证机构实验室需要记录电压、频率、电流曲线时，可选 NH-TR 三相可编程系列并启用 RS485/LAN 上传数据。',
        ],
        en_body=[
            'Typical export grids include 120 V/60 Hz (US, Canada), 100 V/50 or 60 Hz (Japan), 220 V/60 Hz (Korea), 230 V/50 Hz (Europe, Australia) and 127 V/60 Hz. The NH-SP stores more than ten presets so inspectors switch standards from the touch screen.',
            'A complete export test usually covers rated-voltage power and temperature rise, ±10% voltage fluctuation, 50/60 Hz changeover, low-voltage start and over-voltage run. Soft ramping and a programmable sequence automate the cycles.',
            'For high-power appliances choose the NH-TP three-phase unit; certification labs that log voltage, frequency and current can use the NH-TR with RS485/LAN data upload.',
        ],
        points=[
            ('各国规格一键切换', '110/120/127/220/230/240 V 与 50/60 Hz 组合预置，无需重新接线。'),
            ('±10% 电压波动试验', '设定 0–300 V 缓升缓降曲线，自动循环测试。'),
            ('隔离净化供电', '输出隔离变压器，减小电网干扰对测试结果的影响。'),
            ('测试数据可追溯', 'RS485/LAN 上传电压、电流、频率记录，便于出具报告。'),
        ],
        series=['sp-prog', 'tp-std', 'tp-prog'],
    ),
    dict(
        id='motor-test', name='电机与变压器试验', en_name='Motor & Transformer Testing',
        banner='three', icon='motor',
        lead='电机、变压器、电抗器与电动工具的出厂试验与型式试验，需要在不同电压、频率下测量空载电流、损耗、温升与堵转性能。变频电源提供连续可调的电压与频率，一台设备即可覆盖多规格被试品。',
        en_lead='Routine and type tests of motors, transformers, reactors and power tools need variable voltage and frequency to measure no-load current, losses, temperature rise and locked-rotor performance. A frequency converter covers many ratings with one unit.',
        body=[
            '三相异步电机的空载试验一般从 110%–125% 额定电压逐点降至 30% 左右，测量空载电流与铁损；堵转试验需在低电压下测堵转电流与转矩；变频供电还可做 V/f 特性与调速范围试验。NH-TP 三相智能变频电源输出 0–520 V、45–400 Hz 连续可调，三相电压独立闭环，满足逐点记录要求。',
            '变压器空负载损耗测试常用 50 Hz 或 60 Hz 额定频率下的电压、电流与功率测量：变频电源可切换 50/60 Hz，并可在额定电压的 90%–110% 范围内连续调节；配合功率分析仪即可完成空载损耗、负载损耗与变比试验的供电部分。',
            '感性负载启动电流可达额定电流的 3–7 倍，选型时建议按被试品额定功率的 1.5–2 倍选择变频电源容量，并启用软启动；大功率电机试验请选 NH-HP 大功率柜式变频电源或 NH-HM 模块化并联系列。',
        ],
        en_body=[
            'No-load tests of three-phase induction motors step down from 110–125% of rated voltage and record no-load current and iron loss; locked-rotor tests run at low voltage. The NH-TP gives 0–520 V and 45–400 Hz with independent per-phase closed loop.',
            'Transformer no-load and load loss tests run at 50 Hz or 60 Hz rated voltage; the converter switches 50/60 Hz and adjusts continuously within 90–110% of rated voltage.',
            'For inductive loads allow 1.5–2 times the rated power of the test object and enable soft start; for large machines select the NH-HP cabinet or NH-HM modular parallel series.',
        ],
        points=[
            ('逐点调压', '0–520 V 连续可调，满足空载逐点测量与 110% 过压试验。'),
            ('50/60 Hz 切换', '变压器空负载损耗试验常用频率一键切换。'),
            ('软启动', '限制感性负载启动冲击，保护被试品与电源。'),
            ('容性/感性负载适配', '按负载功率因数预留容量，选型更准确。'),
        ],
        series=['tp-std', 'tp-prog', 'hp-cab'],
    ),
    dict(
        id='aerospace-400hz', name='航空军工 400Hz 供电', en_name='Aviation & Defence 400 Hz Ground Power',
        banner='mf400', icon='plane',
        lead='飞机、机载设备、雷达、指挥通信与舰船电子设备普遍采用 115 V/200 V、400 Hz 三相电源。地面通电检查、部件试验与维修保障需要稳定、低噪声、可移动的 400 Hz 电源。',
        en_lead='Aircraft, avionics, radar, command-and-control and naval electronics use 115/200 V, 400 Hz three-phase power. Ground checks, component tests and maintenance need a stable, low-noise, mobile 400 Hz source.',
        body=[
            '传统 400 Hz 电源多为电动发电机组，存在噪声大、效率低、维护频繁的问题。NH-MF 400 Hz 中频静变电源采用 IGBT 逆变 + 隔离变压器输出，效率 ≥ 92%，频率稳定度 ≤ 0.01%，负载突变时电压恢复快，已逐步替代旋变机组。',
            '机型按场景配置：机库与试验室用立式机柜（1–120 kVA）；停机坪地面保障可选拖车式移动底盘、输出电缆盘与航空供电插头、防雨罩；大容量试验站用多柜并联至 300 kVA。',
            '输出电压 115 V（相）/ 200 V（线）三相四线，可按被试设备要求微调电压与频率，用于模拟机上电源的稳态偏差与瞬态变化；设备与台架需要 50 Hz 或宽频可编程供电时，可搭配 NH-TR 三相可编程变频电源使用。',
        ],
        en_body=[
            'Motor-generator sets are noisy, inefficient and maintenance-heavy. The NH-MF static converter uses an IGBT inverter and isolation transformer, with efficiency ≥ 92%, frequency stability ≤ 0.01% and fast recovery on load steps.',
            'Floor cabinets (1–120 kVA) serve hangars and labs; trailer chassis, cable reels, aircraft plugs and rain covers are available for apron ground support; multi-cabinet parallel systems reach 300 kVA for large test stations.',
            'Output is 115 V phase / 200 V line, three-phase four-wire, with fine voltage and frequency trim to emulate steady-state and transient aircraft power.',
        ],
        points=[
            ('115/200 V · 400 Hz', '三相四线中频输出，频率稳定度 ≤ 0.01%。'),
            ('静变替代旋变', '无旋转部件、低噪声、高效率、维护量小。'),
            ('地面保障配套', '拖车、电缆盘、航空插头、防雨罩按需选配。'),
            ('容量 1–300 kVA', '从部件试验到整机地面通电全覆盖。'),
        ],
        series=['mf-400', 'tp-prog'],
    ),
    dict(
        id='shore-power', name='船舶岸电与船用供电', en_name='Ship Shore Power & Marine Supply',
        banner='shore', icon='ship',
        lead='靠港船舶使用辅机发电，油耗高、噪声与排放大。岸电电源把港口 50 Hz 电网变换为船舶所需的 60 Hz（或反向）电源，让船舶靠港期间停机接岸电。',
        en_lead='Ships at berth run auxiliary generators with high fuel use, noise and emissions. A shore power converter changes the 50 Hz port grid into the 60 Hz ship supply (or the reverse) so the ship can shut down generators alongside.',
        body=[
            '国际航行船舶多为 440 V/60 Hz 三相四线制，国内沿海与内河船舶多为 380 V/50 Hz。当港口电网为 50 Hz 时，需要岸电变频电源完成 50 → 60 Hz 变换，并同时把电压稳定在 440 V 左右。',
            'NH-SH 船舶岸电变频电源容量 30–500 kVA，输出电压 400/440 V 连续可调、频率 60 Hz，输出经隔离变压器与港口电网隔离；具备过流、过压、欠压、过温、短路与接地保护，可选船岸连接插头、电缆卷盘与计量表计。',
            '码头改造常用集装箱式或底盘移动式布置，便于快速就位与转场；修造船厂坞内供电、船舶舾装与系泊试验同样适用。船用设备需要 50/60 Hz 双制式试验时，可选用宽频 45–500 Hz 的 NH-TR 三相可编程变频电源。',
        ],
        en_body=[
            'Ocean-going ships generally use 440 V/60 Hz three-phase four-wire, while domestic coastal and river vessels use 380 V/50 Hz. Where the port grid is 50 Hz, a shore power converter performs the 50 → 60 Hz conversion and holds voltage near 440 V.',
            'The NH-SH covers 30–500 kVA with 400/440 V adjustable output at 60 Hz, isolated from the port grid, with full electrical protection and optional ship-to-shore plugs, cable reels and meters.',
            'Containerised or mobile chassis versions suit quay retrofits, shipyard dock supply and outfitting tests. For 50/60 Hz dual-standard equipment testing choose the wide-band NH-TR series.',
        ],
        points=[
            ('50/60 Hz 互转', '港口电网与船舶制式不一致时完成频率变换。'),
            ('船岸电气隔离', '隔离变压器输出，保障船体与人员安全。'),
            ('30–500 kVA', '内河船、沿海船到远洋船靠港供电全覆盖。'),
            ('码头适配', '集装箱式、移动式、船岸插头与电缆卷盘可选。'),
        ],
        series=['shore', 'tp-prog', 'hp-cab'],
    ),
    dict(
        id='pv-storage-test', name='光伏储能并网测试', en_name='PV & Energy Storage Grid Test',
        banner='three', icon='solar',
        lead='光伏逆变器、储能变流器（PCS）、充电桩模块在研发与出厂检验时，需要模拟电网电压、频率的稳态偏差与动态扰动。可编程变频电源作为可调的交流源，为并网测试提供可控的电网条件。',
        en_lead='PV inverters, storage PCS and charger modules need simulated grid voltage and frequency deviations during R&D and production tests. A programmable frequency converter provides the controllable AC source for grid-tie testing.',
        body=[
            '并网测试关注点包括：额定电压与频率下的效率与谐波、电压 ±10% 偏差、频率 47.5–51.5 Hz 偏移、低电压与过电压时的保护动作点、以及多次启停循环。NH-TR 三相可编程变频电源支持 45–500 Hz、0–520 V 连续可调与 50 段序列，可把这些工况编成自动循环。',
            '测试台功率从几千瓦的组串式逆变器到数百千瓦的 PCS 不等：10–50 kVA 选 NH-TR 柜式；100 kVA 以上选 NH-HP 大功率柜式或 NH-HM 模块化并联，N+1 冗余保障长时间测试连续性。',
            '如需与被测设备交换数据，NH-TR 可选 LAN（Modbus-TCP / SCPI）接口，把输出电压、频率、电流实时上传到测试软件，配合功率分析仪与可编程负载完成并网特性评估。',
        ],
        en_body=[
            'Grid-tie tests cover efficiency and harmonics at rated voltage and frequency, ±10% voltage deviation, 47.5–51.5 Hz frequency offset, protection trip points under under/over-voltage and repeated start-stop cycles. The NH-TR offers 45–500 Hz, 0–520 V and a 50-step sequence to automate these conditions.',
            'Bench power ranges from a few kW string inverters to hundreds of kW PCS: choose the NH-TR cabinet up to 50 kVA, and NH-HP or NH-HM parallel systems above 100 kVA.',
            'An optional LAN interface (Modbus-TCP / SCPI) uploads voltage, frequency and current to the test software in real time.',
        ],
        points=[
            ('宽频宽压可编程', '45–500 Hz、0–520 V，覆盖并网标准中的频率电压偏移。'),
            ('50 段序列', '自动完成电压/频率循环、保护动作点扫描。'),
            ('数据上传', 'LAN / RS485 实时上传电压、频率、电流。'),
            ('大功率可扩展', '100 kVA 以上选柜式或模块化并联。'),
        ],
        series=['tp-prog', 'hp-cab', 'hp-mod'],
    ),
    dict(
        id='lab-test', name='实验室与检测机构', en_name='Laboratories & Certification Bodies',
        banner='solutions', icon='flask',
        lead='第三方检测机构、高校实验室与企业研发中心需要可追溯、低谐波、可编程的交流测试电源，用于电器安全、电磁兼容、能效与可靠性试验的供电环节。',
        en_lead='Testing laboratories, universities and R&D centres need traceable, low-harmonic, programmable AC sources for electrical safety, EMC, energy efficiency and reliability testing.',
        body=[
            '实验室供电的核心要求是“可设定、可重复、可记录”：输出电压频率稳定、THD 低、隔离输出不引入电网干扰，并能把每次试验的电压、电流、频率数据保存下来。',
            'NH-SP 单相可编程（0.5–30 kVA）适合小型电器、灯具、电源适配器与元器件测试；NH-TR 三相可编程（3–500 kVA）适合三相设备、整机与并网类产品；NH-PR 机架式（1–15 kVA）可装入 19 英寸机柜，与示波器、功率分析仪组成测试系统。',
            '全部系列标配 RS485，可选 RS232 / LAN，支持上位机读写实时参数；触摸屏带密码权限，防止试验过程中误操作。',
        ],
        en_body=[
            'Lab power must be set-table, repeatable and recordable: stable voltage and frequency, low THD, isolated output and logged test data.',
            'NH-SP single-phase (0.5–30 kVA) suits small appliances, luminaires, adapters and components; NH-TR three-phase (3–500 kVA) suits three-phase equipment and grid-tie products; NH-PR rack-mount (1–15 kVA) integrates into 19-inch test systems.',
            'RS485 is standard on all series, with RS232 / LAN optional for host software data exchange.',
        ],
        points=[
            ('低谐波隔离输出', 'THD ≤ 2%，输出隔离，测试结果不受电网污染影响。'),
            ('可编程可重复', '预置工况一键调用，保证多次试验条件一致。'),
            ('多形态', '台式、立式、机架式、柜式按实验室空间配置。'),
            ('数据接口', 'RS485 / LAN 对接上位机与测试软件。'),
        ],
        series=['sp-prog', 'prog-rack', 'tp-prog'],
    ),
    dict(
        id='medical-it', name='医疗与精密设备供电', en_name='Medical & Precision Equipment Supply',
        banner='single', icon='heart',
        lead='医疗设备、精密仪器、IT 与音视频设备对供电电压稳定度、波形质量与隔离性要求高。变频电源可作为稳压稳频、隔离净化的专用电源使用。',
        en_lead='Medical devices, precision instruments and IT/AV equipment demand stable voltage, clean waveform and isolation. A frequency converter serves as a regulated, isolated dedicated supply.',
        body=[
            '电网电压波动、谐波与瞬态干扰会影响精密仪器的测量重复性。变频电源把市电整流后再逆变输出，输出隔离变压器实现电气隔离，电压稳定度 ≤ ±0.5%、THD ≤ 2%，为设备提供干净的正弦波电源。',
            '出口型医疗与实验设备还需按目标市场电压频率（如 100 V/50 Hz、120 V/60 Hz、230 V/50 Hz）做通电试验，NH-SP 单相可编程变频电源可同时承担“日常供电”与“出口测试”两种角色。',
            '小功率设备与仪器台推荐 NH-SP（0.5–5 kVA）或 NH-PR 机架式（1–15 kVA）；整机功率较大的影像设备、消毒与检验流水线可选 NH-TP 三相系列。',
        ],
        en_body=[
            'Grid fluctuation, harmonics and transients affect measurement repeatability. The converter rectifies and re-inverts mains power, with an isolation transformer on the output, voltage stability ≤ ±0.5% and THD ≤ 2%.',
            'Export medical and laboratory equipment also needs energisation tests at 100 V/50 Hz, 120 V/60 Hz or 230 V/50 Hz, which the NH-SP handles alongside daily supply.',
        ],
        points=[
            ('稳压稳频', '电压稳定度 ≤ ±0.5%，频率稳定度 ≤ 0.01%。'),
            ('输出隔离', '隔离变压器输出，降低共模干扰与漏电风险。'),
            ('纯净正弦波', 'THD ≤ 2%，适合精密仪器与音视频设备。'),
            ('一机两用', '日常稳压供电与出口电网模拟测试兼顾。'),
        ],
        series=['sp-prog', 'sp-std', 'prog-rack'],
    ),
    dict(
        id='production-line', name='产线老化与自动化测试', en_name='Burn-in & Automated Production Testing',
        banner='high', icon='factory',
        lead='家电、电源、充电桩模块、电机与变频器生产线的老化房和自动化测试工位，需要长时间连续、可远程监控的变频供电。',
        en_lead='Burn-in rooms and automated test stations for appliances, power supplies, charger modules, motors and drives need continuous, remotely monitored variable-frequency power.',
        body=[
            '老化测试要求电源连续运行数百小时、故障率低，并能记录每工位的电压、电流与运行时间。NH-TP 三相智能变频电源与 NH-HP 大功率柜式变频电源采用铜排输出、强迫风冷（可水冷），适合 7×24 小时连续运行；NH-HM 模块化并联系列支持 N+1 冗余，单柜检修不停线。',
            '自动化测试方面，NH-TP / NH-TR / NH-HP 均标配 RS485，可选以太网，接入老化房监控或 MES 系统后，可按工位设定电压、频率与老化时长，超限自动报警并记录。',
            '选型建议：单工位功率 × 工位数 × 1.1 余量为所需总容量；若各工位需要独立设定不同电压频率，按工位配置 NH-SP / NH-SD 单相变频电源；若整线统一供电，则配置一台或多台三相大功率变频电源。',
        ],
        en_body=[
            'Burn-in requires hundreds of hours of continuous, low-failure operation with per-station logging of voltage, current and run time. NH-TP and NH-HP use copper busbar output and forced air or water cooling for 24/7 duty; NH-HM adds N+1 redundancy.',
            'RS485 is standard on NH-TP / NH-TR / NH-HP with Ethernet optional, so stations can be set, alarmed and logged from the burn-in room monitoring or MES system.',
            'Sizing: station power × number of stations × 1.1 margin. Use per-station single-phase units where each station needs its own voltage and frequency, or shared three-phase high power units for a common supply.',
        ],
        points=[
            ('连续运行', '铜排输出、强迫风冷/水冷，适合 7×24 小时老化。'),
            ('远程监控', 'RS485 / 以太网接入老化房或 MES 系统。'),
            ('模块化冗余', 'NH-HM N+1 配置，单柜检修不停线。'),
            ('按工位配置', '独立设定选单相系列，整线统一供电选三相大功率。'),
        ],
        series=['tp-std', 'hp-cab', 'hp-mod'],
    ),
]

SOLUTIONS_BY_ID = {s['id']: s for s in SOLUTIONS}