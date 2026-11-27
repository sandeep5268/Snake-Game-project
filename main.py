
from turtle import Screen
from snake import Snake
from food import Food
from score_board import Score

import time

screen = Screen()
screen.title("Snake Game")
screen.setup(width=600,height=600)
screen.bgcolor("black")


screen.tracer(0)
snake = Snake()
food = Food()

score = Score()
score.update()


screen.listen()
screen.onkey(snake.up ,"Up")
screen.onkey(snake.down ,"Down")
screen.onkey(snake.left ,"Left")
screen.onkey(snake.right ,"Right")

game_is_on = True
while game_is_on:
    screen.update()
    time.sleep(0.1)
    snake.move()
    if snake.head.distance(food) < 15:
        food.food_refresh()
        snake.extend()
        score.increase()


    if snake.head.xcor() > 280 or snake.head.ycor() > 280 or snake.head.xcor() < -290 or snake.head.ycor() < -290 :
        game_is_on = False
        score.game_over()

    for segment in snake.new_segment[1:]:
        if snake.head.distance(segment) < 10:
            game_is_on = False
            score.game_over()


screen.exitonclick()








