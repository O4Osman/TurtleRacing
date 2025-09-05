"""A simple turtle racing game using the turtle graphics library."""
import turtle
import time
import random

# Constants
WIDTH, HEIGHT = 700,600
COLORS = ['red', 'blue', 'green', 'orange', 'purple', 'yellow', 'pink', 'brown', 'cyan', 'magenta']

# Functions
def get_number_of_turtles():
    racers = 0
    while True:
        racers = input('Enter the number of racers (2-10): ')
        if racers.isdigit():
            racers = int(racers)
            if 2 <= racers <= 10:
                break
            else:
                print('Please enter a number between 2 and 10.')
        else:
            print('Invalid input. Please enter a number.')

    return racers

# Initialize the turtle screen
def init_turtle():
    screen = turtle.Screen()
    screen.title('Turtle Racing')
    screen.setup(WIDTH, HEIGHT)

# Create turtles
def create_turtles(colors):
    turtles = []
    spacingx = WIDTH // (len(colors) + 1)
    for i, color in enumerate(colors):
        racer = turtle.Turtle()
        racer.color(color)
        racer.shape('turtle')
        racer.left(90)
        racer.penup()
        racer.setpos(-WIDTH//2 + (i + 1) * spacingx,-HEIGHT//2 + 20)
        racer.pendown()
        turtles.append(racer)

    return turtles

# Main logic of the game
def race(colors):
    turtles = create_turtles(colors)
    while True:
        for racer in turtles:
            distance = random.randint(1,20)
            racer.forward(distance)
            x, y = racer.pos()
            if y >= HEIGHT // 2 - 30:
                return colors[turtles.index(racer)]


# Start the game
racers = get_number_of_turtles()
init_turtle()
random.shuffle(COLORS)
colors = COLORS[:racers]
winner = race(colors)

# Announce the winner
print(f'The winner is the {winner} turtle!')
time.sleep(5)