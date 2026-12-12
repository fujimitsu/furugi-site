"""App Store の評価を取得し、紹介ページの表示と JSON-LD (aggregateRating) を同じ値に書き換える。

.github/workflows/update-rating.yml が1日1回実行する。値が変わらなければファイルも変わらない。
ページの「時点」の日付は、値が最後に変わった日 (日本時間)。
取得や書き換えに失敗したら、どのファイルも変更せずにエラーで終わる。

使い方: python3 scripts/update-rating.py
"""

import json
import re
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

APP_ID = "6837215973"
ROOT = Path(__file__).resolve().parent.parent
TODAY = datetime.now(timezone(timedelta(hours=9)))


def text_ja(value, count):
    return f"App Store の評価 {value}（{count:,}件・{TODAY.year}年{TODAY.month}月{TODAY.day}日時点）"


def text_en(value, count):
    unit = "rating" if count == 1 else "ratings"
    return f"{value} on the US App Store ({count:,} {unit}, as of {TODAY:%B} {TODAY.day}, {TODAY.year})"


# (ファイル, App Store の国, 表示の文)
PAGES = [("index.html", "jp", text_ja), ("en/index.html", "us", text_en)]


def fetch(country):
    url = f"https://itunes.apple.com/lookup?id={APP_ID}&country={country}"
    with urllib.request.urlopen(url, timeout=30) as res:
        app = json.load(res)["results"][0]
    average, count = float(app["averageUserRating"]), int(app["userRatingCount"])
    if not (1 <= average <= 5 and count >= 1):
        raise ValueError(f"{country}: 評価の値がおかしい: {average} / {count}")
    return f"{average:.1f}", count


def replace_once(pattern, new, html, path):
    html, n = re.subn(pattern, lambda _: new, html)
    if n != 1:
        raise ValueError(f"{path}: 書き換える場所が {n} か所ある (1か所のはず): {pattern}")
    return html


def update(html, path, value, count, text):
    current = re.search(r'"ratingValue": "([\d.]+)", "ratingCount": (\d+)', html)
    if not current:
        raise ValueError(f"{path}: aggregateRating が見つからない")
    if current.groups() == (value, str(count)):
        return html
    filled = int(float(value) + 0.5)
    stars = "★" * filled + "☆" * (5 - filled)
    html = replace_once(r'"ratingValue": "[\d.]+", "ratingCount": \d+',
                        f'"ratingValue": "{value}", "ratingCount": {count}', html, path)
    return replace_once(r'<p class="rating">.*?</p>',
                        f'<p class="rating"><span aria-hidden="true">{stars}</span> {text(value, count)}</p>', html, path)


def main():
    results = []
    for path, country, text in PAGES:
        value, count = fetch(country)
        old = (ROOT / path).read_text(encoding="utf-8")
        new = update(old, path, value, count, text)
        print(f"{path}: {value} ({count}) {'更新' if new != old else '変更なし'}")
        results.append((path, old, new))
    for path, old, new in results:
        if new != old:
            (ROOT / path).write_text(new, encoding="utf-8")


if __name__ == "__main__":
    main()
