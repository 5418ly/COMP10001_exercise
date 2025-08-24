import PIL.Image as pim

original = pim.open(input("Enter a filename: "))
darkened = pim.new("L", original.size)
for x in range(original.width):
    for y in range(original.height):
        old_colour = original.getpixel((x, y))
        new_colour = 255-old_colour
        darkened.putpixel((x, y), new_colour)

darkened.save("output.png")