
from turtle import Turtle
STARTING_POSITIONS= [(0, 0), (10, 0), (20, 0)]
MOVE_DISTANCE = 20
UP = 90
DOWN = 270
LEFT = 180
RIGHT = 0

class Snake:
    def __init__(self):
        self.new_segment = []
        self.create_snake()
        self.head = self.new_segment[0]
    def create_snake(self):
        for positions in STARTING_POSITIONS:
            self.add_segment(positions)

    def add_segment(self,positions):
        segment1 = Turtle("square")
        segment1.penup()
        segment1.color("white")
        segment1.goto(positions)
        self.new_segment.append(segment1)

    def extend(self):
        self.add_segment(self.new_segment[-1].position())


    def move(self):
        for seg_num in range(len(self.new_segment)-1,0,-1):
            new_x = self.new_segment[seg_num-1].xcor()
            new_y = self.new_segment[seg_num-1].ycor()
            self.new_segment[seg_num].goto(new_x,new_y)

        self.new_segment[0].forward(MOVE_DISTANCE)

    def up(self):
        if self.head.heading() != DOWN:
            self.head.setheading(UP)
    def down(self):
        if self.head.heading() != UP:
            self.head.setheading(DOWN)
    def left(self):
        if self.head.heading() != RIGHT:
            self.head.setheading(LEFT)
    def right(self):
        if self.head.heading() != LEFT:
             self.head.setheading(RIGHT)