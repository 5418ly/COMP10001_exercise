# OPENCV: USE NUMPY MATRICS AS IMAGES!!!
from PIL import Image

n = input("Enter a filename: ")
print("")
with Image.open(n) as f:
    print("Summary of {}".format(n))
    print("Mode: {}".format(f.mode))
    width, height = f.size
    print("Width: {}px".format(width))
    print("Height: {}px".format(height))