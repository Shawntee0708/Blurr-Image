from functools import reduce
from image_lib import Image
   
# add your blur function here
def blur(image):
    width = image.getWidth()
    height = image.getHeight()

    new_image = Image(width, height)

    for x in range(width):
        for y in range(height):

            total_red = 0
            total_green = 0
            total_blue = 0
            count = 0

            for nx in range(x - 1, x + 2):
                for ny in range(y - 1, y + 2):
                    if 0 <= nx < width and 0 <= ny < height:
                        pixel = image.getPixel(nx, ny)
                        r, g, b = pixel
                        total_red += r
                        total_green += g
                        total_blue += b
                        count += 1

            new_red = total_red // count
            new_green = total_green // count
            new_blue = total_blue // count

            new_image.setPixel(x, y, (new_red, new_green, new_blue))

    return new_image
def main():
    my_image = Image("smokey.gif")
    blurred_image = blur(my_image)

    blurred_image.save("smokey_blur.png")
    # call the blur function here
    # save the blurred image to a PNG file here

if __name__ == "__main__":
    main()