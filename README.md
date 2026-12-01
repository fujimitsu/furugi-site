# furugi-site

古着相場チェッカーの公開サイト (GitHub Pages)。

| パス | 用途 |
| --- | --- |
| `/` (`index.html`) | アプリ紹介ページ。App Store の「マーケティング URL」と Google Play の「ウェブサイト」に登録する |
| `/get/` (`get/index.html`) | QR コード用。iOS → App Store、Android → Google Play に自動で移動。PC では両方のボタンを表示 |
| `/app-ads.txt` | AdMob 用。ドメイン直下に置く必要がある |

- `.nojekyll`: GitHub Pages の Jekyll 変換を止めて、ファイルをそのまま配信させる
- 画像 (`assets/`) はアプリのリポジトリ (`furugi-checker/assets/`) から縮小して作成

## 独自ドメインを決めたら

- `index.html` の `og:image` にある `https://YOUR-DOMAIN` を実際のドメインに差し替える
- QR コードは `https://<ドメイン>/get/` で作る
