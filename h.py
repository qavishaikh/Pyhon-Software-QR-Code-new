import qrcode
from PIL import Image, ImageDraw
import numpy as np

def create_instagram_qr(data, filename):

    # Create QR Code
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=12,
        border=4,
    )

    qr.add_data(data)
    qr.make(fit=True)

    # Create QR image
    qr_img = qr.make_image(fill_color="black", back_color="white").convert("RGB")

    width, height = qr_img.size

    # Create Instagram gradient
    gradient = Image.new("RGB", (width, height))
    draw = ImageDraw.Draw(gradient)

    for y in range(height):
        r = int(255 * (y / height))
        g = int(140 * (1 - y / height) + 80)
        b = int(200 * (1 - y / height))

        draw.line((0, y, width, y), fill=(255, g, b))

    # Apply gradient on QR
    qr_pixels = qr_img.load()
    gradient_pixels = gradient.load()

    for x in range(width):
        for y in range(height):
            if qr_pixels[x, y] == (0, 0, 0):
                qr_pixels[x, y] = gradient_pixels[x, y]

    # Save final QR
    qr_img.save(filename)

    print(f"✅ Instagram Style QR Code Saved as {filename}")


if __name__ == "__main__":

    data = input("Enter URL or Text: ")
    filename = input("Enter file name (example: insta_qr.png): ")

    if not filename.endswith(".png"):
        filename += ".png"

    create_instagram_qr(data, filename)