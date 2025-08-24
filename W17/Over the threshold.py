import PIL.Image as pim

original = pim.open(input("Enter a filename: "))
t=int(input("Enter a threshold: "))
darkened = pim.new("L", original.size)
for x in range(original.width):
    for y in range(original.height):
        old_colour = original.getpixel((x, y))
        if old_colour >= t:
            new_colour = 255
        else:
            new_colour = 0
        darkened.putpixel((x, y), new_colour)

darkened.save("output.png")