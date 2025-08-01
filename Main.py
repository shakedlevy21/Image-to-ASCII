import PIL ,colorama
from colorama import just_fix_windows_console, Fore
from PIL import Image

just_fix_windows_console()
#ASCII map
chars = "`^\",:;Il!i~+_-?][}{1)(|\\/tfjrxnuvczXYUJCLQ0OZmwqpdbkhao*#MW&8%B@$"

#File loading
def openimage(image):
    try:
        image = PIL.Image.open(image_path)
    except FileNotFoundError:
        print("File not found")
        exit()
    print("Successfully loaded image!")
    return image

#Convert to RGB
def torgb(image):
    img = image.convert("RGB")
    width, height = img.size
    print("Image size: ", width, "x", height)
    return img

#turn to ASCII
def turnToASCII(img):
    rows = []
    width, height = img.size
    for y in range(height):
        row = ""
        for x in range(width):
            r, g, b = img.getpixel((x, y))
            weight = (r + g + b) / 3
            row += (chars[int(weight % len(chars))])
        rows.append(row)
    return rows

#print
def printascii(img, color):
    for row in turnToASCII(img):
        print(color + row)

image_path = "matrix.jpg"
img = torgb(openimage(image_path))

colors = {
    "red": Fore.RED,
    "green": Fore.GREEN,
    "blue": Fore.BLUE,
    "yellow": Fore.YELLOW,
    "cyan": Fore.CYAN,
    "magenta": Fore.MAGENTA,
    "white": Fore.WHITE
}

user_color = input("Choose a color (red, green, blue, yellow, cyan, magenta, white): ").lower()

# Default to white if user input is invalid
color_choice = colors.get(user_color, Fore.WHITE)

printascii(img, color_choice)








