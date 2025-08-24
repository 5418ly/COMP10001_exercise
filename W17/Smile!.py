import PIL.Image as pim
def img():
    image = pim.new("RGB", (9, 7))
    w = (255,255,255)
    b = (0,0,0)
    for x in range (9):
        for y in range(7):
            image.putpixel((x,y), b)
            pass
    loc = [
        [4,2],
        [4,3],
        [6,2],
        [6,3],
        [3,5],
        [4,6],
        [5,6],
        [6,6],
        [7,5]
    ]
    for pixels in loc:
        image.putpixel((pixels[0]-1,pixels[1]-1), w)
    image.save('smile.png')
img()