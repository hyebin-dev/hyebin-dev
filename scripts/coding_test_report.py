#!/usr/bin/env python3
"""Read-only coding-test aggregation. No solution files or AC flags are modified."""
import json
import os
import re
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import quote
from urllib.request import Request, urlopen

OWNER = "hyebin-dev"
REPOS = {"java-coding-test": ".java", "sql-coding-test": ".sql", "python-coding-test": ".py"}
PLATFORMS = {"codetree", "baekjoon", "programmers", "swea"}
TOKEN = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN")

def get(url, raw=False):
    headers = {"User-Agent": "hyebin-coding-test-report", "Accept": "application/vnd.github.raw+json" if raw else "application/vnd.github+json"}
    if TOKEN:
        headers["Authorization"] = "Bearer " + TOKEN
    with urlopen(Request(url, headers=headers), timeout=30) as response:
        return response.read().decode("utf-8")

def metadata(source):
    result = {}
    for line in source.splitlines()[:25]:
        match = re.match(r"^\s*(?://|#|--|/\*|\*)?\s*\[([^\]]+)\]\s*:\s*(.*?)\s*$", line)
        if match:
            result[match[1].strip().lower()] = match[2].strip()
    return result

def problem_id(path, meta):
    value = meta.get("problem id", "")
    if re.fullmatch(r"(?:PG|BOJ|SWEA)_\d+|CT_[\w-]+", value):
        return value
    for part in path.split("/"):
        m = re.match(r"((?:PG|BOJ|SWEA)_\d+)(?:_|\.|$)|^(CT_[\w-]+)$", part)
        if m:
            return m.group(1) or m.group(2)
    return None

def collect(repo, ext):
    api = f"https://api.github.com/repos/{OWNER}/{repo}"
    tree = json.loads(get(api + "/git/trees/main?recursive=1"))
    if tree.get("truncated"):
        raise RuntimeError(f"Truncated tree: {repo}")
    counts = Counter()
    tags = Counter()
    platforms = Counter()
    seen = set()
    for entry in tree["tree"]:
        path = entry["path"]
        if entry["type"] != "blob" or not path.endswith(ext) or path.split("/")[0] not in PLATFORMS:
            continue
        source = get(api + "/contents/" + quote(path, safe="/") + "?ref=main", raw=True)
        meta = metadata(source)
        key = problem_id(path, meta)
        if not key:
            counts["unidentified"] += 1
            continue
        if key in seen:
            counts["duplicates"] += 1
            continue
        seen.add(key)
        status = meta.get("result", "").upper()
        if status == "AC":
            counts["AC"] += 1
        elif status:
            counts["non-AC"] += 1
        else:
            counts["legacy"] += 1
        platforms[path.split("/")[0]] += 1
        raw_tags = meta.get("tags", "")
        normalized = {t.strip().lower() for t in re.split(r"[,;/]", raw_tags) if t.strip()}
        tags.update(normalized or {"untagged"})
    return counts, platforms, tags

def render():
    lines = ["# 코딩테스트 저장소 집계", "", "생성일(UTC): " + datetime.now(timezone.utc).date().isoformat(), "", "문제 ID 단위로 언어별 중복을 제외합니다. AC는 명시적으로 AC 표시가 있는 문제만 집계합니다. 기존 형식에 결과 표기가 없는 문제는 legacy로 별도 분류하며 채점 통과로 추정하지 않습니다. 태그는 실제 메타데이터만 사용하고 중복 태그를 제거합니다. 태그별 수치는 복수 분류이므로 총 문제 수와 다를 수 있습니다.", "", "| 저장소 | AC | 결과 미기재(legacy) | 기타 결과 | 중복 제외 | ID 미확인 제외 |", "| --- | ---: | ---: | ---: | ---: | ---: | ---: |"]
    detail = []
    for repo, ext in REPOS.items():
        c, p, t = collect(repo, ext)
        lines.append(f"| [{repo}](https://github.com/{OWNER}/{repo}) | {c['AC']} | {c['legacy']} | {c['non-AC']} | {c['duplicates']} | {c['unidentified']} |")
        detail.extend(["", "## " + repo, "", "플랫폼: " + (", ".join(f"{k}: {v}" for k,v in sorted(p.items())) or "등록 문제 없음"), "", "| 태그 | 문제 수 |", "| --- | ---: |"] + [f"| {k.replace(chr(124), '/')} | {v} |" for k,v in sorted(t.items(), key=lambda x: (-x[1],x[0]))])
    return "\n".join(lines + detail) + "\n"

if __name__ == "__main__":
    output = Path("docs/coding-test-report.md")
    output.parent.mkdir(exist_ok=True)
    output.write_text(render(), encoding="utf-8")
    print(output)
