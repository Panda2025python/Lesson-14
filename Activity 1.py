import turtle
turtle.Screen().bgcolor("Red")
turtle.Screen().setup(720,480)
polygon = turtle.Turtle()
num_sides = 6
side_length = 80
angle = 360.0 / num_sides
for i in range(num_sides):
    polygon.forward(side_length)
    polygon.right(angle)
turtle.done()