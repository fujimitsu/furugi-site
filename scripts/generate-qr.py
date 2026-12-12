"""ポスター用の QR コード (get/ ページ) を qr/ に書き出す。

必要: python3 -m pip install --user "qrcode[pil]"
実行: python3 scripts/generate-qr.py

- qr-get.svg       … 印刷用 (ベクター。どの大きさに拡大しても劣化しない)
- qr-get.png       … 2000px の画像 (Canva などベクター非対応のツール用)
- qr-get-icon.png  … 中央にアプリアイコン入り (誤り訂正 H で、隠れた部分を補える)
"""

from pathlib import Path

import qrcode
import qrcode.image.svg
from PIL import Image, ImageDraw

URL = "https://fujimitsu.github.io/furugi-site/get/?ref=poster"  # ref: アクセス計測で流入元を区別する
ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "qr"
SIZE = 2000  # PNG の一辺 (px)。A4 に 5cm で印刷しても 1000dpi 相当
BORDER = 4  # 周りの余白 (モジュール数)。規格上 4 以上必要


def make(error_correction: int) -> qrcode.QRCode:
    qr = qrcode.QRCode(error_correction=error_correction, border=BORDER, box_size=10)
    qr.add_data(URL)
    qr.make(fit=True)
    return qr


def save_png(qr: qrcode.QRCode, path: Path) -> Image.Image:
    img = qr.make_image(fill_color="black", back_color="white").convert("RGB")
    # モジュールの境目がぼやけないよう、最近傍で拡大する
    img = img.resize((SIZE, SIZE), Image.NEAREST)
    img.save(path)
    return img


def main() -> None:
    OUT.mkdir(exist_ok=True)

    # 印刷用 (アイコンなし)。誤り訂正 M: 汚れ・かすれに少し強く、模様が細かくなりすぎない
    plain = make(qrcode.constants.ERROR_CORRECT_M)
    plain.make_image(image_factory=qrcode.image.svg.SvgPathImage).save(OUT / "qr-get.svg")
    save_png(plain, OUT / "qr-get.png")

    # アイコン入り。アイコンは全体の約 22% (面積 5% 弱) に抑え、誤り訂正 H (約 30%) の範囲に収める
    with_icon = make(qrcode.constants.ERROR_CORRECT_H)
    img = save_png(with_icon, OUT / "qr-get-icon.png")
    icon_size = int(SIZE * 0.22)
    pad = int(icon_size * 0.08)
    icon = Image.open(ROOT / "assets" / "icon.png").convert("RGBA").resize((icon_size, icon_size), Image.LANCZOS)
    # 角丸マスク (アプリアイコン風)
    mask = Image.new("L", (icon_size, icon_size), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, icon_size, icon_size), radius=int(icon_size * 0.22), fill=255)
    # アイコンの周りに白い縁を付けて、QR の模様と区別しやすくする
    plate_size = icon_size + pad * 2
    plate_pos = ((SIZE - plate_size) // 2,) * 2
    ImageDraw.Draw(img).rounded_rectangle(
        (*plate_pos, plate_pos[0] + plate_size, plate_pos[1] + plate_size),
        radius=int(plate_size * 0.22),
        fill="white",
    )
    img.paste(icon, ((SIZE - icon_size) // 2,) * 2, mask)
    img.save(OUT / "qr-get-icon.png")

    print(f"wrote {OUT}/qr-get.svg, qr-get.png, qr-get-icon.png ({URL})")


if __name__ == "__main__":
    main()
