#!/usr/bin/env python3
"""
Ingest raw start.gg JSON files (raw/sources/startgg-jp-<year>.json) into
wiki/years/<year>/genres/<genre>/ and rebuild all index files.
"""

import json
import re
from datetime import datetime, timezone, timedelta
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
RAW_DIR = REPO / "raw" / "sources"
WIKI = REPO / "wiki"
YEARS = WIKI / "years"
JST = timezone(timedelta(hours=9))

GENRE_META = {
    "fighting": ("格闘ゲーム", "スト6, GGST, UNI2, スト2, 鉄拳8, GBVSR, KOF, 2XKO, 餓狼CotW, MGCMCE 等"),
    "smash": ("スマブラ", "大乱闘スマッシュブラザーズ SPECIAL"),
    "fps": ("FPS", "VALORANT, Overwatch 2, Apex Legends"),
    "moba": ("MOBA", "League of Legends"),
    "splatoon": ("スプラトゥーン", "スプラトゥーン3"),
    "pokemon": ("ポケモン", "Pokémon Champions / ポケモンSV"),
    "rta": ("RTA", "Real Time Attack（各種マラソン・リレー・TA大会）"),
    "card": ("カードゲーム", "ポケモンカード, 遊戯王マスターデュエル 等"),
    "rhythm": ("音ゲー", "プロジェクトセカイ, beatmania IIDX 等"),
    "racing-action": ("レース・アクション", "F-ZERO, マリオカート, ガンダムEXVS, ロックマンエグゼ"),
    "puzzle-party": ("パズル・パーティ・その他", "ぷよぷよ, マジカミ同窓会, 多タイトル交流 等"),
}


def classify_genre(events: list, name: str) -> tuple[str, str]:
    games = []
    for ev in events or []:
        vg = (ev.get("videogame") or {}).get("name")
        if vg and vg not in games:
            games.append(vg)
    game_str = " / ".join(games[:3]) if games else "要確認"
    if len(games) > 3:
        game_str += f" ほか（全{len(games)}タイトル）"

    joined = (" ".join(games) + " " + name).lower()
    if any(k in joined for k in ["smash", "スマブラ", "マエスマ", "スマバト", "篝火", "ウメブラ", "極冠"]):
        return "smash", game_str
    if any(k in joined for k in [
        "street fighter", "tekken", "guilty gear", "under night", "granblue", "fatal fury",
        "king of fighters", "melty blood", "2xko", "blazblue", "virtua fighter", "marvel vs",
        "dragon ball fighterz", "samurai shodown", "skullgirls", "capcom", "スト6", "鉄拳", "格ゲー"
    ]):
        return "fighting", game_str
    if "splatoon" in joined or "スプラ" in joined:
        return "splatoon", game_str
    if "pokémon" in joined or "pokemon" in joined or "ポケモン" in joined:
        if "tcg" in joined or "card" in joined or "カード" in joined:
            return "card", game_str
        return "pokemon", game_str
    if any(k in joined for k in ["valorant", "overwatch", "apex legends", "counter-strike"]):
        return "fps", game_str
    if "league of legends" in joined:
        return "moba", game_str
    if any(k in joined for k in ["yu-gi-oh", "shadowverse", "card", "tcg", "magic: the gathering"]):
        return "card", game_str
    if any(k in joined for k in ["beatmania", "chunithm", "maimai", "sekai", "sound voltex", "taiko"]):
        return "rhythm", game_str
    if any(k in joined for k in ["mario kart", "f-zero", "gundam", "mega man", "ロックマン"]):
        return "racing-action", game_str
    return "puzzle-party", game_str


def sanitize_slug(raw_slug: str, tid: int) -> str:
    s = raw_slug.replace("tournament/", "")
    s = re.sub(r"[^a-zA-Z0-9\-_]+", "-", s).strip("-").lower()
    if not s:
        s = f"t-{tid}"
    return f"startgg-{s[:60]}"


def parse_frontmatter(path: Path) -> dict:
    txt = path.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---", txt, re.DOTALL)
    if not m:
        return {}
    meta = {}
    for line in m.group(1).splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            meta[k.strip()] = v.strip().strip('"')
    return meta


def ingest_year(year: int) -> int:
    raw_path = RAW_DIR / f"startgg-jp-{year}.json"
    if not raw_path.exists():
        return 0
    nodes = json.loads(raw_path.read_text(encoding="utf-8"))
    added = 0
    for n in nodes:
        tid = n["id"]
        name = (n.get("name") or f"Tournament {tid}").replace('"', "'")
        slug = sanitize_slug(n.get("slug") or "", tid)
        genre, game_str = classify_genre(n.get("events"), name)
        start_at = n.get("startAt")
        if start_at:
            dt = datetime.fromtimestamp(start_at, tz=JST)
            sched = dt.strftime("%Y年%m月%d日")
        else:
            sched = f"{year}年（日程要確認）"

        is_online = n.get("isOnline")
        loc_parts = [p for p in [n.get("addrState"), n.get("city"), n.get("venueName")] if p]
        loc = "オンライン" if is_online else (" / ".join(loc_parts) if loc_parts else "日本（会場要確認）")
        att = n.get("numAttendees") or 0
        if is_online:
            fmt = "オンライン大会"
        elif att >= 128:
            fmt = "大型オフライン大会"
        elif att >= 48:
            fmt = "中規模オフライン大会"
        else:
            fmt = "定例オフライン対戦会"

        url = f"https://www.start.gg/{n.get('slug', '')}"
        out_path = YEARS / str(year) / "genres" / genre / f"{slug}.md"
        out_path.parent.mkdir(parents=True, exist_ok=True)
        if out_path.exists():
            continue

        status = "開催予定" if year >= 2027 else f"{year}年開催確認済み"
        content = f"""---
title: "{name}"
year: {year}
genre: "{genre}"
game: "{game_str.replace('"', "'")}"
organizer: "start.gg主催者（要確認）"
organizer_type: "コミュニティ・有志"
event_format: "{fmt}"
schedule: "{sched}"
location: "{loc.replace('"', "'")}"
attendees: {att}
status: "{status}"
source: "{url}"
---

# {name}

## 基本情報

- **対象タイトル**: {game_str}
- **開催時期（{year}年）**: {sched}
- **開催場所・形式**: {loc}（{fmt}）
- **参加者数（start.gg登録）**: {att}名
- **主催者・運営母体**: start.gg主催者（区分: `コミュニティ・有志` ※詳細要確認）
- **ステータス**: `{status}`

## 概要

start.gg（日本地域）に登録されているコミュニティ大会。

## 関連リンク・ソース

- start.gg ページ: [{url}]({url})
- 一次ソース: `raw/sources/startgg-jp-{year}.json`
- ジャンル一覧: [{GENRE_META[genre][0]} インデックス](index.md)
"""
        out_path.write_text(content, encoding="utf-8")
        added += 1
    return added


def rebuild_indexes():
    year_totals = {}
    for year in [2025, 2026, 2027]:
        y_dir = YEARS / str(year)
        g_root = y_dir / "genres"
        year_count = 0
        genre_counts = {}
        for genre, (gname, gdesc) in GENRE_META.items():
            g_dir = g_root / genre
            g_dir.mkdir(parents=True, exist_ok=True)
            files = sorted([f for f in g_dir.glob("*.md") if f.name != "index.md"])
            genre_counts[genre] = len(files)
            year_count += len(files)

            lines = [
                f"# {gname} — {year}年コミュニティ大会一覧",
                "",
                f"主な対象タイトル: {gdesc}",
                "",
                f"収録件数: **{len(files)}件**",
                "",
            ]
            if files:
                lines += [
                    f"| 大会名 | 対象タイトル | 開催時期（{year}年） | 主催者・運営母体 | 区分 | 形式 |",
                    "| --- | --- | --- | --- | --- | --- |",
                ]
                for f in files:
                    m = parse_frontmatter(f)
                    title = m.get("title", f.stem)
                    game = m.get("game", "要確認")
                    sched = m.get("schedule") or m.get("schedule_2026") or f"{year}年"
                    org = m.get("organizer", "要確認")
                    otype = m.get("organizer_type", "要確認")
                    fmt = m.get("event_format", "その他")
                    lines.append(f"| [{title}]({f.name}) | {game} | {sched} | {org} | `{otype}` | {fmt} |")
            else:
                lines.append("_現在このジャンルの収録大会はありません。今後のリサーチ・インジェストで追加されます。_")
            lines += [
                "",
                f"[← {year}年カタログに戻る](../../index.md) / [全体カタログ（wiki/index.md）](../../../../index.md)",
            ]
            (g_dir / "index.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

        year_totals[year] = year_count
        y_lines = [
            f"# {year}年 日本のゲームコミュニティ大会 — カタログ（Index）",
            "",
            f"現在、**{len(GENRE_META)}ジャンル・計{year_count}件** の大会・コミュニティイベントを記録しています。",
            "",
            "- [コミュニティ大会の定義・判定基準](../../definition.md)",
            "- [更新ログ（log.md）](../../log.md)",
            "- [全年カタログ（wiki/index.md）](../../index.md)",
            "",
            "## ジャンル別一覧",
            "",
            "| ジャンル | 収録数 | 主な対象タイトル |",
            "| --- | --- | --- |",
        ]
        for genre, (gname, gdesc) in GENRE_META.items():
            y_lines.append(f"| [{gname}](genres/{genre}/index.md) | {genre_counts[genre]}件 | {gdesc} |")
        (y_dir / "index.md").write_text("\n".join(y_lines) + "\n", encoding="utf-8")

    # Top wiki/index.md
    (WIKI / "index.md").write_text(f"""# 日本のゲームコミュニティ大会 — 全体カタログ（Index）

年別・ゲームジャンル別に、日本で開催されたゲームのコミュニティ大会を記録しています。

- [コミュニティ大会の定義・判定基準](definition.md)
- [更新ログ（log.md）](log.md)

## 年別カタログ

| 年 | 収録数 | 状況 | カタログ |
| --- | --- | --- | --- |
| **2025年** | {year_totals[2025]}件 | start.gg API＋主要シリーズ収録 | [2025年カタログ](years/2025/index.md) |
| **2026年** | {year_totals[2026]}件 | メイン収録（初期リスト＋Web調査＋start.gg API） | [2026年カタログ](years/2026/index.md) |
| **2027年** | {year_totals[2027]}件 | 開催予定大会を順次追加 | [2027年カタログ](years/2027/index.md) |
""", encoding="utf-8")
    return year_totals


def main():
    a25 = ingest_year(2025)
    a26 = ingest_year(2026)
    a27 = ingest_year(2027)
    totals = rebuild_indexes()

    log_path = WIKI / "log.md"
    log_txt = log_path.read_text(encoding="utf-8")
    log_txt += f"""
## 2026-12-24 — start.gg 公式 GraphQL API からの一括取り込み（2025 / 2026 / 2027）

- `scripts/fetch_startgg.py` により `countryCode: "JP"` の大会データを取得し、`raw/sources/startgg-jp-{{2025,2026,2027}}.json` に保存。
- `scripts/ingest_startgg.py` によりジャンル自動判定・1大会1ファイルで取り込み、全インデックスを再生成。
  - 2025年: +{a25}件（合計 {totals[2025]}件）
  - 2026年: +{a26}件（合計 {totals[2026]}件）
  - 2027年: +{a27}件（合計 {totals[2027]}件）
"""
    log_path.write_text(log_txt, encoding="utf-8")
    print(f"Added: 2025=+{a25}, 2026=+{a26}, 2027=+{a27} | Totals: {totals}")


if __name__ == "__main__":
    main()
