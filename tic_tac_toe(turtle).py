import turtle

# Set up the screen
screen = turtle.Screen()
screen.setup(width=800, height=600)

# Create a turtle
pen = turtle.Turtle()
pen.speed(1)  # Adjust the speed as needed
pen.width(2)

# Draw the outline of the head (circle)
pen.penup()
pen.goto(0, 100)  # Positioning the turtle for the head
pen.pendown()
pen.circle(50)  # Adjust size as necessary for the head

# Draw the neck (simple rectangle)
pen.penup()
pen.goto(-10, 50)  # Positioning the turtle for the neck
pen.pendown()
pen.goto(10, 50)
pen.goto(10, 20)
pen.goto(-10, 20)
pen.goto(-10, 50)

# Draw the shoulders and arms (basic outline)
pen.penup()
pen.goto(-60, 20)
pen.pendown()
pen.goto(60, 20)  # Shoulders
pen.goto(80, -50)  # Right arm
pen.goto(60, 20)  # Return to shoulder
pen.goto(-80, -50)  # Left arm

# Draw the torso
pen.penup()
pen.goto(-40, 20)
pen.pendown()
pen.goto(-40, -100)
pen.goto(40, -100)
pen.goto(40, 20)
pen.goto(-40, 20)

# Hide the turtle
pen.hideturtle()

# Keep the window open
turtle.done()
