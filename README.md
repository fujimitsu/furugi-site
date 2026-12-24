# furugi-site

古着相場チェッカーの公開サイト (GitHub Pages)。独自ドメイン `app.tobata-furugi.com` で公開している (`CNAME` は GitHub が管理するので消さない)。`tobata-furugi.com` (サブドメインなし) は店のサイト (別リポジトリ `tobata-furugi`)。旧 URL `https://fujimitsu.github.io/furugi-site/...` は GitHub が同じパスの新しいドメインへ転送する (このリポジトリを消す・名前を変えると転送が切れる)。

| パス | 用途 |
| --- | --- |
| `/` (`index.html`) | アプリ紹介ページ。App Store の「マーケティング URL」と Google Play の「ウェブサイト」に登録する |
| `/en/` (`en/index.html`) | 紹介ページの英語版。日本語版を直したら、こちらと `sitemap.xml` の `lastmod` も直す |
| `/guide/` (`guide/index.html`) | 解説ページ「古着の相場の調べ方」 |
| `/en/guide/` (`en/guide/index.html`) | 解説ページの英語版。米国の手数料・ドルの計算例に合わせて書いており、日本語版の直訳ではない |
| `/guide/sell-clothes/` (`guide/sell-clothes/index.html`) | 解説ページ「着なくなった服はいくらで売れる？」。家にある服を売りたい個人向け (仕入れの話は書かない)。日本語のみで、英語版はない |
| `/guide/cost/` (`guide/cost/index.html`) | 解説ページ「古着の仕入れ原価計算」(まとめ買いの1着あたりの原価・利益率・仕入れ値の上限) |
| `/en/guide/cost/` (`en/guide/cost/index.html`) | 仕入れ原価計算の英語版。ベール・ドル・eBay 手数料の計算例に合わせて書いている |
| `/guide/mercari-fees/` (`guide/mercari-fees/index.html`) | 解説ページ「メルカリで古着を売ったときの手取り計算 (手数料・送料の早見表)」 |
| `/guide/season/` (`guide/season/index.html`) | 解説ページ「古着が売れる時期」 |
| `/guide/tag-era/` (`guide/tag-era/index.html`) | 解説ページ「古着のタグで年代を見分ける方法」 |
| `/guide/sourcing/` (`guide/sourcing/index.html`) | 解説ページ「古着の仕入れ先の選び方」 |
| `/guide/listing/` (`guide/listing/index.html`) | 解説ページ「古着が売れる出品の書き方」 |
| `/guide/markdown/` (`guide/markdown/index.html`) | 解説ページ「古着が売れないときの値下げと見直し」 |
| `/guide/rn-number/` (`guide/rn-number/index.html`) | 解説ページ「RN番号とは？古着のタグから会社を調べる方法」(FTC のデータベースでの調べ方・年代の目安)。日本語のみで、英語版はない |
| `/en/guide/ebay-fees/` (`en/guide/ebay-fees/index.html`) | 「メルカリで古着を売ったときの手取り計算」の英語版 |
| `/en/guide/season/` (`en/guide/season/index.html`) | 「古着が売れる時期」の英語版 |
| `/en/guide/tag-era/` (`en/guide/tag-era/index.html`) | 「古着のタグで年代を見分ける方法」の英語版 |
| `/en/guide/sourcing/` (`en/guide/sourcing/index.html`) | 「古着の仕入れ先の選び方」の英語版 |
| `/en/guide/listing/` (`en/guide/listing/index.html`) | 「古着が売れる出品の書き方」の英語版 |
| `/en/guide/markdown/` (`en/guide/markdown/index.html`) | 「古着が売れないときの値下げと見直し」の英語版 |
| (解説ページ共通) | 英語版は米国向け (ドル・eBay の手数料) に書いていて、直訳ではない。`/guide/mercari-fees/` の英語版は `/en/guide/ebay-fees/`。各ページの「ほかの解説」、トップの本文 (「古着の売り買いの解説」) とフッターに一覧がある。ページを増減したら、それらと `sitemap.xml` も直す |
| `/sitemap.xml` | 検索エンジン用 |
| `/robots.txt` | 検索エンジン用。`sitemap.xml` の場所を伝える (ドメイン直下でないと効かない) |
| `/app-ads.txt` | AdMob 用 (ドメイン直下に必要)。ストアに登録したウェブサイトのドメインで確認される |
| `/get/` (`get/index.html`) | QR コード用。iOS → App Store、Android → Google Play に自動で移動。PC では両方のボタンを表示 |

- `qr/`: ポスター用の QR コード (`/get/` を指す)。`python3 scripts/generate-qr.py` で再生成 (`python3 -m pip install --user "qrcode[pil]"` が必要)
  - `qr-get.svg`: 印刷用 (ベクター)。`qr-get.png`: 2000px。`qr-get-icon.png`: 中央にアプリアイコン入り
- ストアの評価 (星) は、GitHub Actions (`.github/workflows/update-rating.yml`) が1日1回 App Store から取得し、`index.html` と `en/index.html` の表示と JSON-LD を書き換えてコミットする。手で直さない。リポジトリに60日間動きがないと定期実行が止まるので、その場合は Actions の画面から再開する
- `.nojekyll`: GitHub Pages の Jekyll 変換を止めて、ファイルをそのまま配信させる
- 紹介ページ・解説ページの Google Play リンクには `referrer=utm_...` を付けている (Play Console で流入元を見分けるため。`utm_campaign` は `top_ja` / `top_en` / `guide_ja` / `guide_en` / `cost_ja` / `cost_en` / ほかの解説ページは `<スラッグ>_ja` / `<スラッグ>_en` (例: `mercari_fees_ja`, `ebay_fees_en`))
- `assets/style.css` を変えたら、各ページの `style.css?v=` の値も変える (ブラウザに残った古い CSS で表示が崩れるのを防ぐため)
- `assets/badge-*`: App Store / Google Play の公式バッジ (各社の配布元から取得。Google Play は周囲の余白だけ切り取り)。色や比率は変えない
- `assets/shop-*.webp` は戸畑無人古着店の写真
- トップ (日本語版のみ) の「動画で見る」は YouTube ショート。押されるまでサムネイル (`i.ytimg.com/vi/<ID>/hqdefault.jpg`) だけを表示し、押されたら `youtube-nocookie.com` を読み込む。動画を差し替えるときは `data-video` とサムネイルの ID を両方直す。再生のクリックは GoatCounter で `video-own-shop-top-ja` / `video-other-shop-top-ja` として出る
- 画像 (`assets/`) はアプリのリポジトリ (`furugi-checker/assets/`) から縮小して作成

## URL

- 紹介ページ (マーケティング URL / Google Play のウェブサイト): https://app.tobata-furugi.com/
- 紹介ページの英語版: https://app.tobata-furugi.com/en/
- QR コード: https://fujimitsu.github.io/furugi-site/get/?ref=poster (印刷済みの分。転送で `https://app.tobata-furugi.com/get/?ref=poster` に届く。`scripts/generate-qr.py` と `qr/` はまだ旧 URL)
- アプリの共有本文: https://app.tobata-furugi.com/get/?ref=share (1.1.4 以前のアプリは旧 URL。転送で届く)
- アクセス計測: GoatCounter (https://furugi-checker.goatcounter.com)。`/`・`/en/`・`/guide/`・`/en/guide/`・`/guide/` と `/en/guide/` の下の全解説ページ・`/get/`
  - 流入元は URL に `?ref=掲載先の名前` (半角英数字・`-`・`_`、32文字まで) を付けると参照元に出る。例: `https://app.tobata-furugi.com/?ref=blog-a`
  - ストアのボタンのクリックは `store-appstore-top-ja-hero` のような名前のイベントで出る (ストア・ページ・位置)
  - 自分のアクセスを除くには、そのブラウザで `https://app.tobata-furugi.com/#toggle-goatcounter` を一度開く (もう一度開くと戻る。設定はドメインごとなので、旧 URL で設定していても新しいドメインで開き直す)
  - ドメイン変更 (2026-12-23) でパスが `/furugi-site/...` から `/...` に変わったため、それ以前の集計は旧パスで残っている
- AdMob の `app-ads.txt` はこのリポジトリの直下 (`https://app.tobata-furugi.com/app-ads.txt`) と、店のサイトの直下 (`https://tobata-furugi.com/app-ads.txt`) の両方に置いている (AdMob がサブドメインと親のドメインのどちらを見るか分からないため。中身を変えるときは両方直す)。App Store のマーケティング URL を変えて AdMob で確認済みになるまでは、別リポジトリ `fujimitsu.github.io` の分も消さない
