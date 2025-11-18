import ctypes
import os

def set_wallpaper(image_path):
    abs_path = os.path.abspath(image_path)
    
    result = ctypes.windll.user32.SystemParametersInfoW(20, 0, abs_path, 3)

    if result:
        print(f"Wallpaper set to: {abs_path}")
    else:
        print("Failed to set wallpaper.")

image_path = r"H:\11th\Kartikeya\30.png"

set_wallpaper(image_path)
