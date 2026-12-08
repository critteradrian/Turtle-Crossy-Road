from turtle import Turtle

FONT = ("Courier", 24, "normal")
LEVEL = 1


class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.hideturtle()
        self.penup()
        self.goto(-210, 250)
        self.increase_level()

    def increase_level(self):
        global LEVEL
        self.clear()
        self.write(f"Level: {LEVEL}", False, "center", FONT)
        LEVEL += 1

    def game_over(self):
        self.goto(0, 0)
        self.write("Game over!", False, "center", FONT)
      
