import tkinter as tk
import random
import json
import os
WIDTH = 500
HEIGHT = 500
root = tk.Tk()
root.title("TSIS 4 Snake (No Pygame)")
canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, bg="black")
canvas.pack()
# ---------------- GAME ----------------
snake = [(100, 100)]
direction = (20, 0)
score = 0
level = 1
food = (200, 200)

def spawn_food():
   return (random.randint(0, 24)*20, random.randint(0, 24)*20)

food = spawn_food()

# ---------------- SAVE ----------------
def save_result():
   name = input("Name: ")
   data = []
   if os.path.exists("leaderboard.json"):
       with open("leaderboard.json", "r") as f:
           data = json.load(f)
   data.append({
       "name": name,
       "score": score,
       "level": level
   })
   data = sorted(data, key=lambda x: x["score"], reverse=True)[:10]
   with open("leaderboard.json", "w") as f:
       json.dump(data, f)

# ---------------- MOVE ----------------
def move():
   global food, score, level
   head = snake[0]
   new_head = (head[0] + direction[0], head[1] + direction[1])
   # wall collision
   if new_head[0] < 0 or new_head[1] < 0 or new_head[0] >= WIDTH or new_head[1] >= HEIGHT:
       return False
   # self collision
   if new_head in snake:
       return False
   snake.insert(0, new_head)
   if new_head == food:
       score += 1
       food = spawn_food()
       if score % 5 == 0:
           level += 1
   else:
       snake.pop()
   return True

# ---------------- DRAW ----------------
def draw():
   canvas.delete("all")
   # snake
   for s in snake:
       canvas.create_rectangle(s[0], s[1], s[0]+20, s[1]+20, fill="green")
   # food
   canvas.create_rectangle(food[0], food[1], food[0]+20, food[1]+20, fill="red")
   # UI
   canvas.create_text(80, 10, text=f"Score: {score}", fill="white")
   canvas.create_text(200, 10, text=f"Level: {level}", fill="white")

# ---------------- GAME LOOP ----------------
def game_loop():
   if not move():
       save_result()
       canvas.create_text(250, 250, text="GAME OVER", fill="white", font=("Arial", 30))
       return
   draw()
   root.after(150 - level*5, game_loop)

# ---------------- CONTROLS ----------------
def left(event):
   global direction
   direction = (-20, 0)

def right(event):
   global direction
   direction = (20, 0)

def up(event):
   global direction
   direction = (0, -20)

def down(event):
   global direction
   direction = (0, 20)

root.bind("<Left>", left)
root.bind("<Right>", right)
root.bind("<Up>", up)
root.bind("<Down>", down)
game_loop()
root.mainloop()