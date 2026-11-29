from PIL import Image
import os

def image_to_terminal(image_path):

    image = Image.open(image_path).convert("RGB")

    width = 80
    height = 60

    image = image.resize((width, height), Image.Resampling.NEAREST)

    pixels = list(image.getdata())

    os.system("cls")

    for y in range(0, height, 2):

        line = ""

        for x in range(width):

            top = pixels[y * width + x]
            bottom = pixels[(y + 1) * width + x]

            r1, g1, b1 = top
            r2, g2, b2 = bottom

            line += (
                f"\033[38;2;{r1};{g1};{b1}m"
                f"\033[48;2;{r2};{g2};{b2}m▀"
            )

        print(line + "\033[0m")

image_to_terminal("image.png")