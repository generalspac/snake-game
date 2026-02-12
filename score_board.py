from turtle import Turtle
from snake import Snake
from collision_food import Food

class Score(Turtle):
    def __init__(self):
        super().__init__()
        self.hideturtle()
        self.color("white") #the pen color is going to be white
        self.penup()
        self.number = 0
        self.goto(0,260)
        self.write(f"score:{self.number} ", align="center", font=("Arial", 24, "normal"))

    def increase_score(self):
        self.number+=1
        self.clear()
        self.write(f"score:{self.number} ", align="center", font=("Arial", 24, "normal"))

    def game_over(self):
        self.goto(0,0)
        self.write(f"Game Over ", align="center", font=("Arial", 24, "normal"))



