#!/usr/bin/env python3
"""从 CNS Paper Figure Gallery 静态接口检索候选图件元数据。

只保存元数据，不下载图片。用法：
    python3 scripts/fetch_candidates.py --out candidates.json

接口说明见 https://daydayup-xq.github.io/cns-paper-figure-gallery/llms.txt
两跳检索：terms/{前两字母}.json 取 doc 编号，再到 docs/{分片}.json 取条目。
每个词条最多返回 24 条排序靠前的命中，命中数为接口返回条数，不代表全库总数。
多词短语按各词命中取交集。
"""

import argparse
import json
import sys
import urllib.request

BASE = "https://daydayup-xq.github.io/cns-paper-figure-gallery/api/v1/search"

KEYWORDS = [
    "geophysics", "seismic", "inversion", "subsurface", "tomography",
    "electromagnetic", "physics-informed", "deep learning", "neural network",
    "geological", "earth", "mining", "coal", "data fusion", "digital twin",
    "uncertainty", "benchmark", "3d",
]

# 补充同义词与方法词，命中数单独记录
SUPPLEMENTARY = [
    "waveform", "crust", "fault", "groundwater", "mantle", "reservoir",
    "graph", "multimodal", "fusion", "sensing", "dimensional",
]

# 学科与图型分片，补流程图与定量结果图
FACETS = [
    "hero-disc-energy-env-pat-pipeline",
    "hero-disc-ai-comp-pat-pipeline",
    "hero-disc-phys-eng-pat-pipeline",
    "hero-disc-energy-env-pat-multipanel",
    "results-disc-energy-env-pat-quantitative-benchmark",
    "results-disc-ai-comp-pat-quantitative-benchmark",
]


def get(path):
    req = urllib.request.Request(f"{BASE}/{path}", headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.load(resp)


def term_docs(term):
    try:
        data = get(f"terms/{term[:2]}.json")
    except Exception as exc:
        print(f"警告：词条 {term} 检索失败：{exc}", file=sys.stderr)
        return []
    return data.get("terms", {}).get(term, [])


def keyword_docs(keyword):
    tokens = keyword.replace("-", " ").split()
    sets = [set(term_docs(t)) for t in tokens]
    if not sets:
        return []
    common = set.intersection(*sets) if len(sets) > 1 else sets[0]
    # 保持第一个词的排序
    first = term_docs(tokens[0])
    return [d for d in first if d in common]


def main():
    parser = argparse.ArgumentParser(description="检索画廊候选图件元数据")
    parser.add_argument("--out", default="candidates.json", help="输出 JSON 路径")
    args = parser.parse_args()

    hits = {}
    doc_keywords = {}
    for kw in KEYWORDS + SUPPLEMENTARY:
        docs = keyword_docs(kw)
        hits[kw] = len(docs)
        for d in docs:
            doc_keywords.setdefault(d, []).append(kw)
        print(f"{kw}: {len(docs)}")

    chunks = sorted({d // 200 for d in doc_keywords})
    items = {}
    for c in chunks:
        for it in get(f"docs/{c:02d}.json")["items"]:
            if it["doc"] in doc_keywords:
                it = dict(it)
                it["matched_keywords"] = doc_keywords[it["doc"]]
                items[it["doc"]] = it

    facet_hits = {}
    for facet in FACETS:
        try:
            data = get(f"facets/{facet}.json")
        except Exception as exc:
            print(f"警告：分片 {facet} 检索失败：{exc}", file=sys.stderr)
            continue
        facet_hits[facet] = {
            "total_matches": data.get("total_matches"),
            "returned": data.get("returned"),
        }
        print(f"分片 {facet}: 总命中 {data.get('total_matches')}，返回 {data.get('returned')}")
        for it in data.get("items", []):
            if it["doc"] in items:
                items[it["doc"]].setdefault("matched_facets", []).append(facet)
            else:
                it = dict(it)
                it["matched_keywords"] = []
                it["matched_facets"] = [facet]
                items[it["doc"]] = it

    result = {
        "source": "https://daydayup-xq.github.io/cns-paper-figure-gallery/",
        "keyword_hits": {k: hits[k] for k in KEYWORDS},
        "supplementary_hits": {k: hits[k] for k in SUPPLEMENTARY},
        "facet_hits": facet_hits,
        "candidate_count": len(items),
        "items": [items[d] for d in sorted(items)],
    }
    with open(args.out, "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False, indent=2)
    print(f"去重候选 {len(items)} 张，已写入 {args.out}")


if __name__ == "__main__":
    main()
