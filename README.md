# furugi-site

古着相場チェッカーの公開サイト (GitHub Pages)。

| パス | 用途 |
| --- | --- |
| `/` (`index.html`) | アプリ紹介ページ。App Store の「マーケティング URL」と Google Play の「ウェブサイト」に登録する |
| `/get/` (`get/index.html`) | QR コード用。iOS → App Store、Android → Google Play に自動で移動。PC では両方のボタンを表示 |

- `qr/`: ポスター用の QR コード (`/get/` を指す)。`python3 scripts/generate-qr.py` で再生成 (`python3 -m pip install --user "qrcode[pil]"` が必要)
  - `qr-get.svg`: 印刷用 (ベクター)。`qr-get.png`: 2000px。`qr-get-icon.png`: 中央にアプリアイコン入り
- `.nojekyll`: GitHub Pages の Jekyll 変換を止めて、ファイルをそのまま配信させる
- 画像 (`assets/`) はアプリのリポジトリ (`furugi-checker/assets/`) から縮小して作成

## URL

- 紹介ページ (マーケティング URL / Google Play のウェブサイト): https://fujimitsu.github.io/furugi-site/
- QR コード: https://fujimitsu.github.io/furugi-site/get/
- AdMob の `app-ads.txt` はドメイン直下に必要なので、別リポジトリ `fujimitsu.github.io` に置いている
