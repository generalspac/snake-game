from turtle import Turtle
import random
class Food(Turtle):
    def __init__(self):
        super().__init__()
        self.penup()
        self.shape("circle")
        self.color("blue")
        self.shapesize(stretch_len=0.5,stretch_wid=0.5)
        self.speed("fastest")
        self.refresh()
        #our screen shape is 600 600 divided by -300 300

    def refresh(self):
        """to put the food in a random location"""
        x = random.randint(-280, 280)
        y = random.randint(-280, 280)
        self.goto(x, y)


