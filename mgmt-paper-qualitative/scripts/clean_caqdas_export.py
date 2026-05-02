#!/usr/bin/env python3
from __future__ import annotations

import argparse
import csv
from pathlib import Path


FIELD_ALIASES = {
    "source": ["source", "document", "file", "文件", "文档", "材料"],
    "participant": ["participant", "speaker", "case", "interviewee", "受访者", "对象", "案例"],
    "code": ["code", "node", "theme", "category", "编码", "节点", "主题", "类目"],
    "excerpt": ["excerpt", "quote", "text", "content", "selection", "reference", "引文", "文本", "内容", "片段"],
    "memo": ["memo", "comment", "note", "annotation", "备忘录", "注释", "备注"],
}


def canonical_header(header: str) -> str | None:
    normalized = header.strip().lower()
    for field, aliases in FIELD_ALIASES.items():
        if normalized in [alias.lower() for alias in aliases]:
            return field
    return None


def read_rows(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        if not reader.fieldnames:
            return []
        mapping = {name: canonical_header(name) for name in reader.fieldnames}
        rows: list[dict[str, str]] = []
        for raw in reader:
            row = {field: "" for field in FIELD_ALIASES}
            for original, canonical in mapping.items():
                if canonical:
                    row[canonical] = (raw.get(original) or "").strip()
            if row["code"] or row["excerpt"]:
                rows.append(row)
        return rows


def write_rows(rows: list[dict[str, str]], path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(FIELD_ALIASES))
        writer.writeheader()
        writer.writerows(rows)


def write_evidence_table(rows: list[dict[str, str]], path: Path) -> None:
    grouped: dict[str, list[dict[str, str]]] = {}
    for row in rows:
        grouped.setdefault(row["code"], []).append(row)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=["code", "n_quotes", "sample_excerpt", "sample_source", "memo"])
        writer.writeheader()
        for code, items in sorted(grouped.items()):
            sample = items[0]
            writer.writerow({
                "code": code,
                "n_quotes": len(items),
                "sample_excerpt": sample["excerpt"],
                "sample_source": sample["source"] or sample["participant"],
                "memo": sample["memo"],
            })


def main() -> int:
    parser = argparse.ArgumentParser(description="Normalize NVivo/MAXQDA/ATLAS.ti CSV exports into a common evidence table.")
    parser.add_argument("input_csv", type=Path)
    parser.add_argument("output_csv", type=Path)
    parser.add_argument("--evidence-output", type=Path)
    args = parser.parse_args()

    rows = read_rows(args.input_csv)
    write_rows(rows, args.output_csv)
    if args.evidence_output:
        write_evidence_table(rows, args.evidence_output)
    print(f"normalized_rows={len(rows)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

