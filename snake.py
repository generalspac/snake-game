from turtle import Turtle

class Snake:
    def __init__(self):

        turtle1 = Turtle()
        turtle2 = Turtle()
        turtle2.goto(-20, 0)
        turtle3 = Turtle()
        turtle3.goto(-40, 0)
        self.body = [turtle1,turtle2,turtle3] #these are the turtles who composed our snake (the last one is the tail)

    def add_tail(self):
        tail=Turtle()
        tail.color("white")
        tail.shape("square")
        tail.penup()
        x=self.body[len(self.body)-1].xcor()
        tail.goto(x-20,0)
        self.body.append(tail)
    def color(self):
        for snake in self.body:
            snake.color("white")
            snake.shape("square")
            snake.penup()
    def move_way(self):
        for _ in range(len(self.body) - 1, 0, -1):
            new_x = self.body[_ - 1].xcor()
            new_y = self.body[_ - 1].ycor()
            self.body[_].goto(new_x, new_y)
        self.body[0].forward(20)
    def turn_left(self):
            self.body[0].left(90)

    def turn_right(self):
            self.body[0].right(90)

    def move_up(self):
            self.body[0].setheading(90)  # Définir l'orientation vers le haut
            self.body[0].forward(20)

    def move_down(self):
            self.body[0].setheading(270)  # Définir l'orientation vers le bas
            self.body[0].forward(20)
