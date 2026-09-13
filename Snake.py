import turtle
import time
import random
delay=0.1

#Set up the screen
wn=turtle.Screen()
wn.title("Snake Game by @PRATYUSH")
wn.bgcolor("green")
wn.setup(width=600,height=600)
wn.tracer(0)#turns off the screen updates

#Snake head
head=turtle.Turtle()
head.speed(0)
head.shape("square")
head.color("black")
head.penup()
head.goto(0,0)
head.setheading(90)
head.showturtle()
#Snake food
food=turtle.Turtle()
food.speed(0)
food.shape("circle")
food.color("red")
food.penup()
food.goto(0,100)
head.showturtle()

segments=[]

def go_up():
    if head.heading()!=270:
        head.setheading(90)
def go_down():
    if head.heading()!=90:
        head.setheading(270)
def go_left():
    if head.heading()!=0:
        head.setheading(180)
def go_right():
    if head.heading()!=180:
        head.setheading(0)

#Functions
def move():
    if head.heading()==90:
        y=head.ycor()
        head.sety(y+20)
    elif head.heading()==270:
        y=head.ycor()
        head.sety(y-20)
    elif head.heading()==0:
        x=head.xcor()
        head.setx(x+20)
    elif head.heading()==180:
        x=head.xcor()
        head.setx(x-20)
#keyboard bindings
wn.listen()
wn.onkeypress(go_up,"w")
wn.onkeypress(go_down,"s")
wn.onkeypress(go_left,"a")
wn.onkeypress(go_right,"d")
while True:
    wn.update()
    #check for a collision with the border
    if head.xcor()>290 or head.xcor()<-290 or head.ycor()>290 or head.ycor()<-290:
        time.sleep(1)
        head.goto(0,0)
        head.setheading(90)
        #hide the segments
        for segment in segments:
            segment.goto(1000,1000)
            #clear the segments list
            segments.clear()

    #check for a collision with the food

    if head.distance(food)<20:
        x=random.randint(-290,290)
        y=random.randint(-290,290)
        food.goto(x,y)
        #add a segment
        new_segment=turtle.Turtle()
        new_segment.speed(0)
        new_segment.shape("square")
        new_segment.color("grey")
        new_segment.penup()
        segments.append(new_segment)

    #move the end segments first in reverse order
    for index in range(len(segments)-1,0,-1):
        x=segments[index-1].xcor()
        y=segments[index-1].ycor()
        segments[index].goto(x,y)
    #move segment 0 to where the head is 
    if len(segments)>0:
        x=head.xcor()
        y=head.ycor()
        segments[0].goto(x,y)


    move()
    for segment in segments:
        if segment.distance(head)<20:
            time.sleep(1)
            head.goto(0,0)
            head.setheading(90)
            #hide the segments
            for segment in segments:
                segment.goto(1000,1000)
                #clear the segments list
                segments.clear()
    time.sleep(delay)

wn.mainloop()



