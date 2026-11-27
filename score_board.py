from turtle import Turtle
FONT =("Arial",15,"bold")
ALIGNMENT = "center"
class Score(Turtle):
    def __init__(self):
        super().__init__()
        self.val= 0
        self.penup()
        self.color("red")
        self.goto(0, 270)
        self.hideturtle()
        self.update()


    def update(self):
        self.write(f"Score : {self.val}",False,align=ALIGNMENT,font=FONT)

    def game_over(self):
        self.goto(0,0)
        self.write("GAME OVER", False,align=ALIGNMENT, font=FONT)

    def increase(self):
        self.val+=1
        self.clear()
        self.update()


