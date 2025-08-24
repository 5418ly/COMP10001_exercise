import PIL.Image as pim
def img():
    image = pim.new("RGB", (50, 50))
    w = (255,255,255)
    b = (0,0,0)
    for x in range (50):
        for y in range(50):
            image.putpixel((x,y), b)
            pass

    for x in range(0,50):
        image.putpixel((x,x), w)
        image.putpixel((x,-x-1), w)
    image.save('output.png')
img()