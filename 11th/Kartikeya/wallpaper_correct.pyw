import ctypes
import os

def set_wallpaper(image_path):
    path = os.path.abspath(image_path)
    ctypes.windll.user32.SystemParametersInfoW(20, 0, path, 3)

set_wallpaper(r"H:\11th\Kartikeya\30.png")
