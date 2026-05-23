import qrcode

# Function to generate QR Code
def generate_qr_code(data, file_name):

    # Create QR object
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=10,
        border=4
    )

    # Add data
    qr.add_data(data)
    qr.make(fit=True)

    # Generate image
    img = qr.make_image(fill_color="black", back_color="white")

    # Save image
    img.save(file_name)

    print(f"✅ QR Code saved successfully as '{file_name}'")


# Main Program
if __name__ == "__main__":

    data = input("Enter text or URL: ")
    file_name = input("Enter file name (example: myqr.png): ")

    # Automatically add .png if user forgets
    if not file_name.endswith(".png"):
        file_name += ".png"

    generate_qr_code(data, file_name)