import tkinter as tk
from tkinter import *
from tkinter import ttk
from tkinter import messagebox
from tkinter.ttk import *

root = tk.Tk()
root.title('Which Fruit Are You?')

canvas = tk.Canvas(root, width=500, height=300)
canvas.pack(side=LEFT, fill=BOTH, expand=True)

scrollbar = ttk.Scrollbar(root, orient=VERTICAL, command=canvas.yview)
scrollbar.pack(side=RIGHT, fill=Y)

canvas.configure(yscrollcommand=scrollbar.set)

frame = tk.Frame(canvas)
canvas.create_window((0, 0), window=frame, anchor='nw')

frame.bind('<Configure>', lambda e: canvas.configure(scrollregion=canvas.bbox('all')))

v1 = StringVar(value=None)
v2 = StringVar(value=None)
v3 = StringVar(value=None)
v4 = StringVar(value=None)
v5 = StringVar(value=None)
v6 = StringVar(value=None)
v7 = StringVar(value=None)
v8 = StringVar(value=None)
v9 = StringVar(value=None)
v10 = StringVar(value=None)

question_1 = {
    "Extroverted" : "1", 
    "Introverted" : "2", 
    "Mildly Introverted" : "3", 
    "Mildly Extroverted" : "4"
}
question_2 = {
    "Drink a nice warm drink with a good book" : "2", 
    "Go on a hike in the mountains" : "3", 
    "Go out with friends" : "4", 
    "Go shopping" : "1"
}
question_3 = {
    "Honesty" : "2", 
    "Intelligence" : "4", 
    "Kindness" : "3", 
    "Bravery" : "1"
}
question_4 = {
    "Spring" : "1", 
    "Summer" : "4", 
    "Autumn" : "2", 
    "Winter" : "3"
}
question_5 = {
    "Chemistry" : "4", 
    "Math" : "2", 
    "Physics" : "1", 
    "Biology" : "3"
}
question_6 = {
    "In a large bustling city" : "1", 
    "In a remote cottage in the mountains" : "2", 
    "Next to the ocean" : "4", 
    "On a farm in the plains" : "3"
}
question_7 = {
    "Instagram" : "1", 
    "Twitter" : "3", 
    "Reddit" : "2", 
    "Tumblr" : "4"
}
question_8 = {
    "Procrastinate until the last minute" : "4", 
    "Schedule times to work on it every day" : "2", 
    "Get it done immediately and then relax" : "3", 
    "Work on it here and there when you feel like it" : "1"
}
question_9 = {
    "Buy a sports car" : "4", 
    "Make a donation to charity" : "3", 
    "Save/Invest" : "2", 
    "Travel across the world" : "1"
}
question_10 = {
    "Discuss your stress with loved ones" : "2", 
    "Contemplate your stress alone" : "3", 
    "Escapism" : "4", 
    "Exercise" : "1"
}

def calculate_score():
    score = 0
    score += int(v1.get()) + int(v2.get()) + int(v3.get()) + int(v4.get()) + int(v5.get()) + int(v6.get()) + int(v7.get()) + int(v8.get()) + int(v9.get()) + int(v10.get())
    if score >=10 and score <= 17:
        fruit = "Dragonfruit"
        messagebox.showinfo("Result", "You are a Dragonfruit!")

    elif score >= 18 and score <= 24:
        fruit = "Tomato"
        messagebox.showinfo("Result", "You are a Tomato!")
    elif score >= 25 and score <= 31:
        fruit = "Banana"
        messagebox.showinfo("Result", "You are a Banana!")
    else:
        fruit = "Grapefruit"
        messagebox.showinfo("Result", "You are a Grapefruit!")

    return fruit

question1 = tk.Label(frame, text="1: How social are you?", font=("Arial", 12, "bold"))
question1.pack(side = TOP, anchor = W, padx = 10, pady = 8)
for (text, value) in question_1.items():
    Radiobutton(frame, text = text, variable = v1, value = value).pack(side = TOP, ipady = 5, anchor = W)
question2 = tk.Label(frame, text="2: How would you like to spend a day off?", font=("Arial", 12, "bold"))
question2.pack(side = TOP, anchor = W, padx = 10, pady = 8)
for (text, value) in question_2.items():
    Radiobutton(frame, text = text, variable = v2, value = value).pack(side = TOP, ipady = 5, anchor = W)
question3 = tk.Label(frame, text="3: What trait is most important to you?", font=("Arial", 12, "bold"))
question3.pack(side = TOP, anchor = W, padx = 10, pady = 8)
for (text, value) in question_3.items():
    Radiobutton(frame, text = text, variable = v3, value = value).pack(side = TOP, ipady = 5, anchor = W)
question4 = tk.Label(frame, text="4: Pick a season.", font=("Arial", 12, "bold"))
question4.pack(side = TOP, anchor = W, padx = 10, pady = 8)
for (text, value) in question_4.items():
    Radiobutton(frame, text = text, variable = v4, value = value).pack(side = TOP, ipady = 5, anchor = W)
question5 = tk.Label(frame, text="5: Which of these is your favorite STEM subject?", font=("Arial", 12, "bold"))
question5.pack(side = TOP, anchor = W, padx = 10, pady = 8)
for (text, value) in question_5.items():
    Radiobutton(frame, text = text, variable = v5, value = value).pack(side = TOP, ipady = 5, anchor = W)
question6 = tk.Label(frame, text="6: Where is your dream location to live?", font=("Arial", 12, "bold"))
question6.pack(side = TOP, anchor = W, padx = 10, pady = 8)
for (text, value) in question_6.items():
    Radiobutton(frame, text = text, variable = v6, value = value).pack(side = TOP, ipady = 5, anchor = W)
question7 = tk.Label(frame, text="7: Which social media platform do you primarily use?", font=("Arial", 12, "bold"))
question7.pack(side = TOP, anchor = W, padx = 10, pady = 8)
for (text, value) in question_7.items():
    Radiobutton(frame, text = text, variable = v7, value = value).pack(side = TOP, ipady = 5, anchor = W)
question8 = tk.Label(frame, text="8: How do you work on large projects?", font=("Arial", 12, "bold"))
question8.pack(side = TOP, anchor = W, padx = 10, pady = 8)
for (text, value) in question_8.items():
    Radiobutton(frame, text = text, variable = v8, value = value).pack(side = TOP, ipady = 5, anchor = W)
question9 = tk.Label(frame, text="9: You just won the lottery, what's the first thing you do?", font=("Arial", 12, "bold"))
question9.pack(side = TOP, anchor = W, padx = 10, pady = 8)
for (text, value) in question_9.items():
    Radiobutton(frame, text = text, variable = v9, value = value).pack(side = TOP, ipady = 5, anchor = W)
question10 = tk.Label(frame, text="10: How do you deal with stress?", font=("Arial", 12, "bold"))
question10.pack(side = TOP, anchor = W, padx = 10, pady = 8)
for (text, value) in question_10.items():
    Radiobutton(frame, text = text, variable = v10, value = value).pack(side = TOP, ipady = 5, anchor = W)
submit_btn = tk.Button(frame, text="Submit", command=calculate_score, font=("Arial", 14, "bold"))
submit_btn.pack(side = TOP, padx = 10, pady = 12, anchor = W)

# what fruit are you?
grapefruit_val = tk.IntVar()
grapefruit_val.set(0)
banana_val = tk.IntVar()
banana_val.set(0)
tomato_val = tk.IntVar()
tomato_val.set(0)
dragonfruit_val = tk.IntVar()
dragonfruit_val.set(0)

root.mainloop()
