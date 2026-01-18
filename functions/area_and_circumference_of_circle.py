import math
def circle_states(radius):
    area = math.pi *radius**2
    circumference = math.pi*2*radius
    return area, circumference
a,c = circle_states(20)
print(f"area of circle is: %.2f"%a, "circumference of circle is: %.2f"%c)