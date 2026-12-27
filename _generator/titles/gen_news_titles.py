# -*- coding: utf-8 -*-
"""生成三站新闻标题（每站 5000 条）并输出 Excel / JSON"""
import random, re, sys, json, os, time
from collections import Counter, defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pools, templates

TARGET = 5000
SEED = 20261227
BAD_PATTERNS = ["，，", "。。", "：：", "？？", "的的", "，，", "  ", "None", "{", "}", "、？", "，。", "：，", "？，", "？。", "。？", "，：", "：？"]
BANNED_WORDS = ["第一品牌", "行业第一", "全网最低", "国家级", "绝对", "100%", "电话", "微信", "QQ", "手机号"]


def norm_text(t):
    return re.sub(r"[^0-9a-zA-Z\u4e00-\u9fff]", "", t).lower()


def grams(s, n=4):
    return set(s[i:i + n] for i in range(len(s) - n + 1))


def phrase_sim(a, b):
    ba = set(norm_text(a)[i:i+2] for i in range(len(norm_text(a))-1))
    bb = set(norm_text(b)[i:i+2] for i in range(len(norm_text(b))-1))
    if not ba or not bb:
        return 0.0
    return len(ba & bb) / len(ba | bb)


def pretty_spacing(t):
    t = re.sub(r"([\u4e00-\u9fff])([0-9A-Za-z])", r"\1 \2", t)
    t = re.sub(r"([0-9A-Za-z])([\u4e00-\u9fff])", r"\1 \2", t)
    t = re.sub(r" {2,}", " ", t)
    return t.strip()


def valid_title(t, core_keywords):
    if not (14 <= len(t) <= 40):
        return False
    for b in BAD_PATTERNS:
        if b in t:
            return False
    for w in BANNED_WORDS:
        if w in t:
            return False
    if t[-1] in "，、：:；;":
        return False
    # 相邻重复词（如“码头码头”“电源电源”）
    if re.search(r"([\u4e00-\u9fff]{2,4})\1", t):
        return False
    if not any(k in t for k in core_keywords):
        return False
    return True


def pool_of(site, f):
    if f == "angle":
        return templates.LANGLES
    if f == "scene":
        return site.get("scenes")
    if f in site and site[f]:
        return site[f]
    if f.endswith("2") and f[:-1] in site and site[f[:-1]]:
        return site[f[:-1]]
    return None


def choose_slots(site, fields, rng):
    mapping = {}
    used = {}
    for f in fields:
        pool = pool_of(site, f)
        tries = 0
        while True:
            v = rng.choice(pool)
            if f in ("tech2", "metric2", "prod2", "action2"):
                base = {"tech2": "tech", "metric2": "metric", "prod2": "prod", "action2": "action"}[f]
                if v == mapping.get(base):
                    tries += 1
                    if tries < 20:
                        continue
            mapping[f] = v
            break
    return mapping


def expand_lt(lt_tpl, mapping):
    try:
        return lt_tpl.format(**mapping)
    except KeyError:
        return mapping.get("kw", "")


def generate_site(site, extra, target=TARGET, seed=SEED):
    rng = random.Random(seed)
    all_tpls = templates.COMMON + extra
    # 过滤本站可用模板
    usable = []
    for tpl in all_tpls:
        fields = [f for _, f, _, _ in __import__("string").Formatter().parse(tpl["text"]) if f]
        if all(pool_of(site, f) for f in fields):
            usable.append((tpl, fields))
    # 每模板候选量
    per_tpl = 120
    cands = []
    seen = set()
    for tpl, fields in usable:
        made, attempts = 0, 0
        while made < per_tpl and attempts < per_tpl * 40:
            attempts += 1
            m = choose_slots(site, fields, rng)
            if "prod" in fields and "prod2" in fields and site.get("prod_pairs"):
                m["prod"], m["prod2"] = rng.choice(site["prod_pairs"])
            try:
                title = pretty_spacing(tpl["text"].format(**m))
            except Exception:
                continue
            # 对比/替代模板避免同一对象
            if "alt" in fields and ("kw" in fields):
                if m["alt"] == m["kw"] or m["alt"] in m["kw"] or m["kw"] in m["alt"]:
                    continue
            if "prod" in fields and "kw" in fields:
                if phrase_sim(m["prod"], m["kw"]) > 0.5:
                    continue
            if "prod2" in fields and ("prod" in fields):
                if m["prod"] == m["prod2"] or m["prod"] in m["prod2"] or m["prod2"] in m["prod"]:
                    continue
            if not valid_title(title, site["core_keywords"]):
                continue
            nt = norm_text(title)
            if nt in seen:
                continue
            seen.add(nt)
            cands.append((title, tpl["cat"], tpl["text"], expand_lt(tpl.get("lt", "{kw}"), m), m.get("kw", ""), dict(m)))
            made += 1
    rng.shuffle(cands)
    print(f"[{site['key']}] templates={len(usable)} candidates={len(cands)}")

    # 匹配核心关键词：取标题中出现的最长核心词
    kws_sorted = sorted(site["core_keywords"], key=len, reverse=True)

    def match_kw(title):
        for k in kws_sorted:
            if k in title:
                return k
        return site["primary"]

    def greedy(thr, cap_per_tpl=120):
        inv = defaultdict(list)
        sel = []
        sel_grams = []
        tpl_count = Counter()
        # 同模板最多 120 条，同长尾词也做限制避免堆叠
        lt_count = Counter()
        for title, cat, tpl_text, lt, kw0, slots in cands:
            if len(sel) >= target:
                break
            if tpl_count[tpl_text] >= cap_per_tpl:
                continue
            if lt and lt_count[lt] >= 6:
                continue
            g = grams(norm_text(title))
            if len(g) < 4:
                continue
            counts = {}
            for gram in g:
                lst = inv.get(gram)
                if lst:
                    for idx in lst:
                        counts[idx] = counts.get(idx, 0) + 1
            min_shared = int(thr / (1 + thr) * len(g) * 1.25)
            bad = False
            for idx, c in counts.items():
                if c < min_shared:
                    continue
                gs = sel_grams[idx]
                jac = c / (len(g) + len(gs) - c)
                if jac > thr:
                    bad = True
                    break
            if bad:
                continue
            idx = len(sel)
            sel.append(dict(title=title, cat=cat, tpl=tpl_text, lt=lt, kw=match_kw(title), slots=slots))
            sel_grams.append(g)
            for gram in g:
                inv[gram].append(idx)
            tpl_count[tpl_text] += 1
            lt_count[lt] += 1
        return sel

    selected = []
    for thr in (0.48, 0.52, 0.56, 0.60, 0.65):
        selected = greedy(thr)
        print(f"[{site['key']}] thr={thr} selected={len(selected)}")
        if len(selected) >= target:
            # 记录实际阈值
            site["_thr"] = thr
            break
    if len(selected) < target:
        raise RuntimeError(f"{site['key']} 仅生成 {len(selected)} 条，不足 {target}")
    # 记录最终最大成对相似度（抽样全量检测：用倒排近似）
    return selected


if __name__ == "__main__":
    for site, extra in ((pools.BIANPIN, templates.BIANPIN_EXTRA), (pools.ZHONGPIN, templates.ZHONGPIN_EXTRA), (pools.ANDIAN, templates.ANDIAN_EXTRA)):
        t0 = time.time()
        sel = generate_site(site, extra)
        print(f"[{site['key']}] done n={len(sel)} time={time.time()-t0:.1f}s")
        print("分类:", Counter(x["cat"] for x in sel))
        print("长度: min=%d max=%d avg=%.1f" % (min(len(x["title"]) for x in sel), max(len(x["title"]) for x in sel), sum(len(x["title"]) for x in sel) / len(sel)))
        print("模板覆盖:", len(set(x["tpl"] for x in sel)), "长尾词数:", len(set(x["lt"] for x in sel)))
        rng = random.Random(1)
        for x in rng.sample(sel, 25):
            print("  *", x["title"], "|", x["cat"], "|", x["lt"])
        out = f"rows_{site['key']}.json"
        json.dump(sel, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print("saved", out)