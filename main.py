from turtle import Turtle, Screen
from paddle import Paddle
from ping import Ping
from score import Score
import time

#create screen
s=Screen()
s.bgcolor("black")
s.setup(width=1200, height=920)
s.tracer(0)
l_score=Score((-290,410))
r_score=Score((290,410))

#create right and move paddle
right_paddle=Paddle((580,0))
s.listen()
s.onkey(right_paddle.move_up,"Up")
s.onkey(right_paddle.move_down,"Down")

#create left paddle(w,s) keys
left_paddle=Paddle((-580,0))
s.onkey(left_paddle.move_up,"w")
s.onkey(left_paddle.move_down,"s")

#create ball
ping=Ping()
y_pos=[]
for n in range(-450,450,30):
    y_pos.append((0,n))
print(y_pos)
for i in y_pos:
    t=Turtle()
    t.shapesize(0.5)
    t = Turtle(shape="square")
    t.color("white")
    t.penup()
    t.speed("fastest")
    t.goto(i)



game_on=True
while game_on:
    time.sleep(ping.fast)
    s.update()
    ping.move()

    #detect collision with top and bottom
    if ping.ycor()>440 or ping.ycor()<-440:
        ping.bounce_y()

    #detect collision with right paddle
    if ping.distance(right_paddle)<70 and ping.xcor()>560 or ping.distance(left_paddle)<70 and ping.xcor()<-560:
        ping.bounce_x()

    if ping.xcor()<-600 :
        r_score.scoring()
        ping.move_to_r()

    if ping.xcor()>600:
        l_score.scoring()
        ping.move_to_l()

    if r_score.count>10 and r_score.count>l_score.count:
        r_score.right_game_over()
        game_on=False
    if l_score.count>10 and l_score.count>r_score.count:
        l_score.left_game_over()
        game_on=False












s.exitonclick()