import tkinter as tk
from tkinter import messagebox

def window_processing():
    grapefruit = grapefruit_cnt.get()
    banana = banana_cnt.get()
    tomato = tomato_cnt.get()
    dragonfruit = dragonfruit_cnt.get()

    sebastian = sebastian_cnt.get()
    maru = maru_cnt.get()
    alex = alex_cnt.get()
    emily = emily_cnt.get()

    autumn = autumn_cnt.get()
    winter = winter_cnt.get()
    spring = spring_cnt.get()
    summer = summer_cnt.get()



# what fruit are you?
grapefruit_cnt = tk.IntVar()
grapefruit_cnt.set(0)
banana_cnt = tk.IntVar()
banana_cnt.set(0)
tomato_cnt = tk.IntVar()
tomato_cnt.set(0)
dragonfruit_cnt = tk.IntVar()
dragonfruit_cnt.set(0)

# what stardew valley character are you?
sebastian_cnt = tk.IntVar()
sebastian_cnt.set(0)
maru_cnt = tk.IntVar()
maru_cnt.set(0)
alex_cnt = tk.IntVar()
alex_cnt.set(0)
emily_cnt = tk.IntVar()
emily_cnt.set(0)

# what season are you
autumn_cnt = tk.IntVar()
autumn_cnt.set(0)
winter_cnt = tk.IntVar()
winter_cnt.set(0)
spring_cnt = tk.IntVar()
spring_cnt.set(0)
summer_cnt = tk.IntVar()
summer_cnt.set(0)
