from turtle import Turtle
class Score(Turtle):
    def __init__(self,position):
        super().__init__()
        self.ht()
        self.count=0
        self.color("white")
        self.penup()
        self.goto(position)
        self.write(self.count, False,  font=("Verdana", 35, "bold"))

    def scoring(self):
        self.clear()
        self.color("white")
        self.ht()
        self.count+=1
        self.write(self.count, False, font=("Verdana", 35, "bold"))

    def left_game_over(self):
        self.clear()
        self.ht()
        self.color("red")
        self.goto(0,0)
        self.write(f"GAME OVER---LEFT WINS---", False, align="center", font=("Verdana", 35, "bold"))

    def right_game_over(self):
        self.clear()
        self.ht()
        self.color("red")
        self.goto(0,0)
        self.write(f"GAME OVER---RIGHT WINS---", False, align="center", font=("Verdana", 35, "bold"))



