import PIL.Image as pim

original = pim.open(input("Enter a filename: "))
wm = int(input("Enter a width multiplier: "))
hm = int(input("Enter a height multiplier: "))
# wm = 1
# hm = 2
# original = pim.open("astronaut.png")
w,h = original.size
darkened = pim.new("L", (w*wm,h*hm))
for x in range(original.width):
    for y in range(original.height):
        old_colour = original.getpixel((x, y))
        # new_colour = int(( old_colour[0] + old_colour[1] + old_colour[2] )/3)
        # print(new_colour)
        for x_offset in range(0,wm):
            for y_offset in range(0,hm):
                darkened.putpixel((x*wm+x_offset, y*hm+y_offset),old_colour)

darkened.save("output.png")