import random
import turtle as t

command=input("Choose color")

t.penup()
t.turtlesize(5)
t.shape("turtle")
t.color(command)
t.speed(2)
while True:
    t.forward(random.randint(1, 100))
    t.left(random.randint(1, 360))