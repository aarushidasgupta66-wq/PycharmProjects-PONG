from turtle import Turtle
import random
class Ping(Turtle):

    def __init__(self):
        super().__init__()
        direct=[-5,-6,-7,-8,-9,-10,5,6,7,8,9,10]
        self.penup()
        self.shape("circle")
        self.color("white")
        self.x_move=random.choice(direct)
        self.y_move=random.choice(direct)
        self.fast=0.06



    def move(self):
        new_x=self.xcor()+self.x_move
        new_y=self.ycor()+self.y_move
        self.goto(new_x,new_y)

    def bounce_y(self):
        self.y_move*= -1


    def bounce_x(self):
        self.x_move*= -1
        self.fast *= 0.7

    def move_to_l(self):
        self.goto(0,0)
        self.fast = 0.06
        self.x_move = -abs(self.x_move)

    def move_to_r(self):
        self.goto(0,0)
        self.fast = 0.06
        self.x_move=abs(self.x_move)



