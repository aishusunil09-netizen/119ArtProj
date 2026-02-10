import turtle
import random

# Set up screen
screen = turtle.Screen()
screen.bgcolor("lightblue")

#create sun
painter = turtle.Turtle()
painter.penup()
painter.goto(-500,400)
painter.color("yellow")
painter.width(200)
painter.pendown()
painter.circle(40)


# Create turtle
painter.speed(0)
painter.width(2)
painter.penup()
painter.goto(0,150)
painter.pendown()

# List of colors
colors = ["red", "orange", "yellow", "green", "blue", "purple"]

# Starting size
size = 1

# Draw spiral flower
for i in range(60):  # iteration (looping)
    painter.color(colors[i % len(colors)])
    
    # Conditional execution
    if size > 90:
        size = 5
    
    # Draw a petal
    painter.circle(size)
    
    # Movement
    painter.left(20)
    size += 3

#draw stem
painter.penup()
painter.goto(-10,0)
painter.pendown()
painter.color("green")
painter.begin_fill()
painter.right(210)
painter.forward(300)
painter.left(90)
painter.forward(10)
painter.left(90)
painter.forward(300)
painter.left(90)
painter.forward(10)
painter.end_fill()

#draw leaf
painter.penup()
painter.goto(0,-110)
painter.begin_fill()
painter.pendown()
painter.setheading(270)
painter.circle(20, 120, 20)
painter.setheading(90)
painter.goto(0, -150)
painter.end_fill()

painter.penup()
painter.goto(-510, -300) # Move to bottom left
painter.pendown()
painter.right(90)
painter.color("green")
painter.begin_fill()
for _ in range(2):
    painter.forward(1500)
    painter.right(90)
    painter.forward(200)
    painter.right(90)
painter.end_fill()

painter.hideturtle()
screen.mainloop()
