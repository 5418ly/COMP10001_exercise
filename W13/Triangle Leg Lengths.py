import math
def triangle_legs(a, b):
    return ( sorted([ a*math.cos(math.radians(b) ), a*math.sin(math.radians(b) ) ])[0], sorted([ a*math.cos(math.radians(b) ), a*math.sin(math.radians(b) ) ])[1])