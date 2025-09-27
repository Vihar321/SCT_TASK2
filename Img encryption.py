from PIL import Image
import numpy as np

def encrypt_image(image_path, method="swap", key=42):

    img = Image.open(image_path)
    pixels = np.array(img)
    
    if method == "swap":
        encrypted = np.flipud(pixels)
        print("Image encrypted by swapping pixels!")
    
    elif method == "math":
        encrypted = (pixels.astype('int32') + key) % 256   
        encrypted = encrypted.astype('uint8')              
        print("Image encrypted using math trick!")

    encrypted_img = Image.fromarray(encrypted.astype('uint8'))
    encrypted_img.save("encrypted_image.png")
    print("Encrypted image saved as 'encrypted_image.png'.")

def decrypt_image(encrypted_path, method="swap", key=42):
    img = Image.open(encrypted_path)
    pixels = np.array(img)
    
    if method == "swap":
        decrypted = np.flipud(pixels)
        print("Image decrypted by swapping pixels back!")
    
    elif method == "math":
        decrypted = (pixels - key) % 256
        print("Image decrypted by reversing math trick!")
    
    decrypted_img = Image.fromarray(decrypted.astype('uint8'))
    decrypted_img.save("decrypted_image.png")
    print("Decrypted image saved as 'decrypted_image.png'.")

print("Welcome to the Easy Image Encryptor by AP!")
image_path = input("Enter the name of the image file (e.g., 'photo.jpg'): ")
method = input("Type 'swap' to swap pixels or 'math' for the math trick: ")
key = int(input("Enter a secret number (any number, default 42): ") or "42")
encrypt_image(image_path, method, key)