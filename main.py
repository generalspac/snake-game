from turtle import Turtle, Screen
import time
from collision_food import Food
from snake import Snake
from score_board import Score

screen = Screen()
screen.tracer(0)  # not to show what is going on on the screen
screen.setup(width=600, height=600)
screen.title("snake game")
screen.bgcolor("black")
my_snake=Snake()
my_score=Score()
my_snake.color()

food = Food()

screen.listen()
screen.onkey(my_snake.turn_left, "Left")
screen.onkey(my_snake.turn_right, "Right")
screen.onkey(my_snake.move_up,"Up")
screen.onkey(my_snake.move_down,"Down")

start = True
while start: #a loop for moving our snake
    time.sleep(0.1)
    screen.update()
    my_snake.move_way()

    #detect collision food and increase the score
    longueur=len(my_snake.body)
    if my_snake.body[0].distance(food)<30:
        food.refresh()
        my_snake.add_tail()
        my_score.increase_score()

    #detect collision with wall and tail
    if my_snake.body[0].xcor()>290 or my_snake.body[0].ycor()>290  or my_snake.body[0].xcor()<-290 or my_snake.body[0].ycor()<-290:
        my_score.game_over()
        start=False
    if (my_snake.body[len(my_snake.body)-1].xcor()== my_snake.body[0].xcor()) and (my_snake.body[len(my_snake.body)-1].ycor()== my_snake.body[0].ycor()):
        my_score.game_over()
        start = False


screen.exitonclick()
