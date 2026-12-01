# furugi-site

古着相場チェッカーの公開サイト (GitHub Pages)。

| パス | 用途 |
| --- | --- |
| `/` (`index.html`) | アプリ紹介ページ。App Store の「マーケティング URL」と Google Play の「ウェブサイト」に登録する |
| `/get/` (`get/index.html`) | QR コード用。iOS → App Store、Android → Google Play に自動で移動。PC では両方のボタンを表示 |

- `.nojekyll`: GitHub Pages の Jekyll 変換を止めて、ファイルをそのまま配信させる
- 画像 (`assets/`) はアプリのリポジトリ (`furugi-checker/assets/`) から縮小して作成

## URL

- 紹介ページ (マーケティング URL / Google Play のウェブサイト): https://fujimitsu.github.io/furugi-site/
- QR コード: https://fujimitsu.github.io/furugi-site/get/
- AdMob の `app-ads.txt` はドメイン直下に必要なので、別リポジトリ `fujimitsu.github.io` に置いている
