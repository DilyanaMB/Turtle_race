from turtle import Turtle, Screen
import random

screen = Screen()
is_race_on = False
screen.setup(width=500, height=400)
user_choice = screen.textinput(title="Make your bet",
                               prompt="Which turtle will win the game? Choose a colour "
                                      "(red/yellow/purple/blue/green/orange)")
colours = ['red', 'orange', 'yellow', 'green', 'blue', 'purple']
y_positions = [-100, -60, -20, 20, 60, 100]
turtles = []

for turtle_index in range(0, 6):
    turtle = Turtle('turtle')
    turtle.penup()
    turtle.color(colours[turtle_index])
    turtle.goto(x=-230, y=y_positions[turtle_index])
    turtles.append(turtle)

if user_choice:
    is_race_on = True

while is_race_on:
    end_position_x = 250
    for turtle in turtles:
        rand_distance = random.randint(0, 10)
        turtle.forward(rand_distance)
        if turtle.xcor() > 230:
            winning_color = turtle.pencolor()
            is_race_on = False
            if winning_color == user_choice:
                print(f'You win! {user_choice} has won!')
            else:
                print(f'You lose! {winning_color} has won!')

screen.exitonclick()
