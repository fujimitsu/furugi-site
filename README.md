# furugi-site

古着相場チェッカーの公開サイト (GitHub Pages)。

| パス | 用途 |
| --- | --- |
| `/` (`index.html`) | アプリ紹介ページ。App Store の「マーケティング URL」と Google Play の「ウェブサイト」に登録する |
| `/en/` (`en/index.html`) | 紹介ページの英語版。日本語版を直したら、こちらと `sitemap.xml` の `lastmod` も直す |
| `/guide/` (`guide/index.html`) | 解説ページ「古着の相場の調べ方」 |
| `/en/guide/` (`en/guide/index.html`) | 解説ページの英語版。米国の手数料・ドルの計算例に合わせて書いており、日本語版の直訳ではない |
| `/sitemap.xml` | 検索エンジン用。`robots.txt` はドメイン直下でないと効かないため、別リポジトリ `fujimitsu.github.io` に置いている |
| `/get/` (`get/index.html`) | QR コード用。iOS → App Store、Android → Google Play に自動で移動。PC では両方のボタンを表示 |

- `qr/`: ポスター用の QR コード (`/get/` を指す)。`python3 scripts/generate-qr.py` で再生成 (`python3 -m pip install --user "qrcode[pil]"` が必要)
  - `qr-get.svg`: 印刷用 (ベクター)。`qr-get.png`: 2000px。`qr-get-icon.png`: 中央にアプリアイコン入り
- ストアの評価 (星) は、GitHub Actions (`.github/workflows/update-rating.yml`) が1日1回 App Store から取得し、`index.html` と `en/index.html` の表示と JSON-LD を書き換えてコミットする。手で直さない。リポジトリに60日間動きがないと定期実行が止まるので、その場合は Actions の画面から再開する
- `.nojekyll`: GitHub Pages の Jekyll 変換を止めて、ファイルをそのまま配信させる
- 紹介ページ・解説ページの Google Play リンクには `referrer=utm_...` を付けている (Play Console で流入元を見分けるため。`utm_campaign` は `top_ja` / `top_en` / `guide_ja` / `guide_en`)
- `assets/style.css` を変えたら、各ページの `style.css?v=` の値も変える (ブラウザに残った古い CSS で表示が崩れるのを防ぐため)
- `assets/badge-*`: App Store / Google Play の公式バッジ (各社の配布元から取得。Google Play は周囲の余白だけ切り取り)。色や比率は変えない
- `assets/shop-*.webp` は戸畑無人古着店の写真
- 画像 (`assets/`) はアプリのリポジトリ (`furugi-checker/assets/`) から縮小して作成

## URL

- 紹介ページ (マーケティング URL / Google Play のウェブサイト): https://fujimitsu.github.io/furugi-site/
- 紹介ページの英語版: https://fujimitsu.github.io/furugi-site/en/
- QR コード: https://fujimitsu.github.io/furugi-site/get/?ref=poster
- アプリの共有本文: https://fujimitsu.github.io/furugi-site/get/?ref=share
- アクセス計測: GoatCounter (https://furugi-checker.goatcounter.com)。`/`・`/en/`・`/guide/`・`/en/guide/`・`/get/`
  - 流入元は URL に `?ref=掲載先の名前` (半角英数字・`-`・`_`、32文字まで) を付けると参照元に出る。例: `https://fujimitsu.github.io/furugi-site/?ref=blog-a`
  - ストアのボタンのクリックは `store-appstore-top-ja-hero` のような名前のイベントで出る (ストア・ページ・位置)
  - 自分のアクセスを除くには、そのブラウザで `https://fujimitsu.github.io/furugi-site/#toggle-goatcounter` を一度開く (もう一度開くと戻る)
- AdMob の `app-ads.txt` はドメイン直下に必要なので、別リポジトリ `fujimitsu.github.io` に置いている
