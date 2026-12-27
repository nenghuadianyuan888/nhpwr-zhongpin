# -*- coding: utf-8 -*-
"""批量新闻文章：加载 news_bulk/{sub}.json，供生成器拼装到 D.NEWS 与分页列表。"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
BULK_DIR = HERE / 'news_bulk'
DATE = '2026-12-27'

CAT_SLUG = {
    '技术文章': 'tech', '选型指南': 'select', '维护与故障': 'maint', '行业资讯': 'industry',
    '对比问答': 'compare', '应用案例': 'case', '采购与报价': 'buy', '公司新闻': 'company',
}
SLUG_CAT = {v: k for k, v in CAT_SLUG.items()}
ALL_CATS = ['技术文章', '选型指南', '维护与故障', '行业资讯', '对比问答', '应用案例', '采购与报价', '公司新闻']
CAT_DESC = {
    '技术文章': '变频电源原理、关键指标、测试方法与工程经验',
    '选型指南': '容量计算、系列对比、安装条件与选型清单',
    '维护与故障': '巡检保养、报警排查与现场故障定位',
    '行业资讯': '产业趋势、应用变化与电源配置思路',
    '对比问答': '相近设备的差异对照与常见问题解答',
    '应用案例': '典型工况的方案拆解、实施节点与验收要点',
    '采购与报价': '报价构成、询价清单与合同验收条款',
    '公司新闻': '项目交付、出厂检验与现场调试记录',
}
PAGE_SIZE = 48

_cache = {}


def load_bulk(sub):
    if sub not in _cache:
        arr = []
        p = BULK_DIR / ('%s.json' % sub)
        if p.exists():
            arr = json.loads(p.read_text(encoding='utf-8'))
        # 每天定时发布的新文章以 JSONL 追加，避免整份大 JSON 反复改写
        xp = BULK_DIR / ('%s_extra.jsonl' % sub)
        if xp.exists():
            for line in xp.read_text(encoding='utf-8').splitlines():
                line = line.strip()
                if line:
                    try:
                        arr.append(json.loads(line))
                    except Exception:
                        pass
        for n in arr:
            n['bulk'] = True
            n.setdefault('en_title', n['title'])
            n.setdefault('en_summary', n['summary'])
        _cache[sub] = arr
    return _cache[sub]


def attach(D):
    """把批量文章追加到 D.NEWS，并把栏目列表补全为 8 个分类。"""
    sub = D.SITE['sub']
    bulk = load_bulk(sub)
    if bulk and not getattr(D, '_bulk_attached', False):
        D.NEWS = list(D.NEWS) + bulk
        D._bulk_attached = True
    D.NEWS_CATS = ['全部'] + ALL_CATS
    return D


def news_sorted(D):
    """按发布日期倒序（同日保持原顺序：人工精选在前、批量文章按编号）。"""
    return sorted(D.NEWS, key=lambda n: n['date'], reverse=True)


def cat_of_slug(slug):
    return SLUG_CAT.get(slug)


def page_path(page, cat_slug=None):
    if cat_slug:
        return 'news/cat-%s.html' % cat_slug if page == 1 else 'news/cat-%s-%d.html' % (cat_slug, page)
    return 'news/index.html' if page == 1 else 'news/page-%d.html' % page


def page_count(total, size=PAGE_SIZE):
    return max(1, (total + size - 1) // size)