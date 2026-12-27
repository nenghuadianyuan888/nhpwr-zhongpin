# -*- coding: utf-8 -*-
"""公共信息：公司资料、联系方式。"""

COMPANY = {
    'name': '济南能华机电设备有限公司',
    'short': '能华机电',
    'en': 'Jinan Nenghua Electromechanical Equipment Co., Ltd.',
    'en_short': 'NENGHUA POWER',
    'brand': '能华机电',
    'addr': '济南市高新区联合财富广场1号楼1506',
    'tel': '0531-68684888',
    'mobile': '18766446695',
    'wechat': '18766446695',
    'whatsapp': '+8618766446695',
    'email': '18766446695@163.com',
    'hours': '周一至周六 08:30–18:00',
    'postcode': '250101',
    'addr_en': 'Room 1506, Building 1, Lianhe Caifu Plaza, High-tech Zone, Jinan, Shandong, China',
    'hours_en': 'Mon–Sat 08:30–18:00 (CST)',
    'root_domain': 'nhpwr.com',
}

# 全站统一口径
NOTE = '注：本页参数为系列典型值，产品不断改进，具体以合同技术协议为准。'


def kva_models(pairs):
    """[(kva, code_suffix)] -> 生成型号元组"""
    return pairs