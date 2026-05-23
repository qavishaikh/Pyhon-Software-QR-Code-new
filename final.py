import qrcode
from PIL import Image, ImageDraw
import os

# =========================================
# INSTAGRAM STYLE QR CODE WITH CENTER LOGO
# =========================================

def create_instagram_qr(data, output_file, logo_path=None):

    # Create QR Code
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=12,
        border=4,
    )

    qr.add_data(data)
    qr.make(fit=True)

    # Base QR
    qr_img = qr.make_image(fill_color="black", back_color="white").convert("RGB")

    width, height = qr_img.size

    # =========================================
    # CREATE INSTAGRAM GRADIENT
    # =========================================

    gradient = Image.new("RGB", (width, height))
    draw = ImageDraw.Draw(gradient)

    for y in range(height):

        r = 255

        g = int(180 - (y / height) * 100)

        b = int(0 + (y / height) * 120)

        draw.line((0, y, width, y), fill=(r, g, b))

    # =========================================
    # APPLY GRADIENT TO QR
    # =========================================

    qr_pixels = qr_img.load()
    gradient_pixels = gradient.load()

    for x in range(width):
        for y in range(height):

            # Replace black pixels with gradient
            if qr_pixels[x, y] == (0, 0, 0):
                qr_pixels[x, y] = gradient_pixels[x, y]

    # =========================================
    # ADD CENTER LOGO
    # =========================================

    if logo_path and os.path.exists(logo_path):

        logo = Image.open(logo_path).convert("RGBA")

        # Resize logo
        logo_size = width // 4
        logo = logo.resize((logo_size, logo_size))

        # Create white background circle
        circle_bg = Image.new("RGBA", (logo_size + 20, logo_size + 20), (255, 255, 255, 0))
        draw_circle = ImageDraw.Draw(circle_bg)

        draw_circle.ellipse(
            (0, 0, logo_size + 30, logo_size + 30),
            fill=(255, 255, 255, 255)
        )

        # Paste logo on circle
        circle_bg.paste(logo, (10, 10), logo)

        # Center position
        pos = (
            (width - circle_bg.size[0]) // 2,
            (height - circle_bg.size[1]) // 2
        )

        qr_img.paste(circle_bg, pos, circle_bg)

    # =========================================
    # SAVE QR
    # =========================================

    qr_img.save(output_file)

    print(f"\n✅ VIP Instagram Style QR Saved as: {output_file}")


# =========================================
# MAIN PROGRAM
# =========================================

if __name__ == "__main__":

    data = input("Enter URL or Text: ")

    output_file = input("Enter Output File Name (example: myqr.png): ")

    logo_path = input("Enter Logo Image Path (example: logo.png): ")

    if not output_file.endswith(".png"):
        output_file += ".png"

    create_instagram_qr(data, output_file, logo_path)