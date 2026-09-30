import turtle

def square(s):
    for _ in range(4):
        turtle.forward(s)
        turtle.right(90)

turtle.speed(0) 
turtle.left(90)

size = 180

for _ in range(100):
    square(size)
    size *= 0.95
    turtle.left(10)

turtle.done()
