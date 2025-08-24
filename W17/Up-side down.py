import PIL.Image as pim

original = pim.open(input("Enter a filename: "))
# original = pim.open("astronaut.png")
darkened = pim.new("L", original.size)
for x in range(original.width):
    for y in range(original.height):
        old_colour = original.getpixel((x, y))
        # new_colour = int(( old_colour[0] + old_colour[1] + old_colour[2] )/3)
        # print(new_colour)
        darkened.putpixel((-x-1, -y-1), old_colour)

darkened.save("output.png")