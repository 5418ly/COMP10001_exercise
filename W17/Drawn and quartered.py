import PIL.Image as pim
def img():
    image = pim.new("RGB", (32,24))
    w = (255,255,255)
    b = (0,0,0)
    for x in range (32):
        for y in range(24):
            image.putpixel((x,y), b)
            pass

    for x in range (32):
        for y in range(24):
            new_x= x-32//2
            new_y= y-24//2+1
            if new_x<0 and new_y>0:
                image.putpixel((x,y), w)
            if new_x>0 and new_x<0:
                image.putpixel((x,y), w)
    for x in range (16,32):
        for y in range(0,12):
            image.putpixel((x,y), w)

    image.save('output.png')
img()