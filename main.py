import turtle as t
from random import randint

my_turtle = t.Turtle()
my_turtle.screen.title("Czarne dziury")
my_turtle.penup()
my_turtle.screen.colormode(255)
my_turtle.shape("classic")
my_turtle.hideturtle()
my_turtle.shapesize(2, 3, 2)
Y = 170
my_turtle.goto(-300, Y)


def move_to_next_circle(the_turtle):
    the_turtle.setheading(0)
    the_turtle.forward(200)
    the_turtle.setheading(180)


def draw_circle(the_turtle, kolor, fragmenty: int):
    if type(fragmenty) != int:
        raise TypeError("Fragmenty muszą być liczbą całkowitą!!!")
    the_turtle.setheading(180)
    the_turtle.color(kolor)
    the_turtle.fillcolor("black")
    the_turtle.begin_fill()
    for _ in range(int(360 / fragmenty)):
        the_turtle.stamp()
        the_turtle.forward(fragmenty)
        the_turtle.right(fragmenty)
    the_turtle.end_fill()


colors_list = ["purple", "red", "blue", "green", "yellow", "orange", "lightblue", "white", "brown", "gray", "cyan", "lime"]
fragments_list = [3, 4, 5, 6, 8, 9, 10, 12, 15, 18, 20, 24]
for i in range(12):
    if i % 4 == 0 and i != 0:
        Y -= 160
        my_turtle.goto(-300, Y)
    random_color = randint(0, len(colors_list) - 1)
    random_fragments = randint(0, len(fragments_list) - 1)
    draw_circle(my_turtle, colors_list[random_color], fragments_list[random_fragments])
    move_to_next_circle(my_turtle)
my_turtle.screen.mainloop()
