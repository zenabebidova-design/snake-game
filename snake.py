import tkinter as tk
import random

WIDTH = 400
HEIGHT = 400
SIZE = 20

window = tk.Tk()
window.title("Snake Game")

canvas = tk.Canvas(window, width=WIDTH, height=HEIGHT, bg="black")
canvas.pack()

snake = [(100,100),(80,100),(60,100)]
direction = "Right"

food = None

def create_food():
    global food
    x = random.randint(0,(WIDTH-SIZE)//SIZE)*SIZE
    y = random.randint(0,(HEIGHT-SIZE)//SIZE)*SIZE
    food = canvas.create_rectangle(x,y,x+SIZE,y+SIZE,fill="red")

def draw_snake():
    canvas.delete("snake")
    for x,y in snake:
        canvas.create_rectangle(x,y,x+SIZE,y+SIZE,fill="green",tag="snake")

def move():
    global snake
    
    x,y = snake[0]

    if direction == "Right":
        x += SIZE
    elif direction == "Left":
        x -= SIZE
    elif direction == "Up":
        y -= SIZE
    elif direction == "Down":
        y += SIZE

    new_head = (x,y)

    if new_head in snake:
        game_over()
        return

    snake.insert(0,new_head)

    fx,fy,_,_ = canvas.coords(food)

    if x == fx and y == fy:
        canvas.delete(food)
        create_food()
    else:
        snake.pop()

    draw_snake()
    window.after(100,move)

def change_direction(event):
    global direction
    key = event.keysym

    if key == "Up" and direction != "Down":
        direction = "Up"
    elif key == "Down" and direction != "Up":
        direction = "Down"
    elif key == "Left" and direction != "Right":
        direction = "Left"
    elif key == "Right" and direction != "Left":
        direction = "Right"

def game_over():
    canvas.create_text(WIDTH/2,HEIGHT/2,text="GAME OVER",fill="white",font=("Arial",30))

window.bind("<Key>",change_direction)

create_food()
draw_snake()
move()

window.mainloop()