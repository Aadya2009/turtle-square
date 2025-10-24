import turtle

# Creating canvas
turtle.Screen().bgcolor("pink")

sc = turtle.Screen()
sc.setup(800, 600)

# Turtle object creation
board = turtle.Turtle()

# Creating a square
for i in range(4):
    board.forward(100)
    board.left(90)

# Keep window open
turtle.done()