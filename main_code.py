import tkinter as tk
from tkinter import *
from tkinter import ttk
from tkinter import messagebox
from tkinter.ttk import *

root = tk.Tk()
root.title('Menu')

def open_quiz_one():
    quiz_one = tk.Toplevel()
    quiz_one.title('Which Fruit Are You?')

    canvas = tk.Canvas(quiz_one, width=500, height=750)
    canvas.pack(side=LEFT, fill=BOTH, expand=True)

    scrollbar = ttk.Scrollbar(quiz_one, orient=VERTICAL, command=canvas.yview)
    scrollbar.pack(side=RIGHT, fill=Y)

    canvas.configure(yscrollcommand=scrollbar.set)

    frame = tk.Frame(canvas)
    canvas.create_window((0, 0), window=frame, anchor='nw')

    frame.bind('<Configure>', lambda e: canvas.configure(scrollregion=canvas.bbox('all')))

    q_1_question_1 = tk.Label(frame, text="1: How social are you?", font=("Arial", 12, "bold"))
    q_1_question_1.pack(side = TOP, anchor = W, padx = 10, pady = 8)
    for (text, value) in question_1.items():
        Radiobutton(frame, text = text, variable = v1, value = value).pack(side = TOP, ipady = 5, anchor = W)
    q_1_question_2 = tk.Label(frame, text="2: How would you like to spend a day off?", font=("Arial", 12, "bold"))
    q_1_question_2.pack(side = TOP, anchor = W, padx = 10, pady = 8)
    for (text, value) in question_2.items():
        Radiobutton(frame, text = text, variable = v2, value = value).pack(side = TOP, ipady = 5, anchor = W)
    q_1_question_3 = tk.Label(frame, text="3: What trait is most important to you?", font=("Arial", 12, "bold"))
    q_1_question_3.pack(side = TOP, anchor = W, padx = 10, pady = 8)
    for (text, value) in question_3.items():
        Radiobutton(frame, text = text, variable = v3, value = value).pack(side = TOP, ipady = 5, anchor = W)
    q_1_question_4 = tk.Label(frame, text="4: Pick a season.", font=("Arial", 12, "bold"))
    q_1_question_4.pack(side = TOP, anchor = W, padx = 10, pady = 8)
    for (text, value) in question_4.items():
        Radiobutton(frame, text = text, variable = v4, value = value).pack(side = TOP, ipady = 5, anchor = W)
    q_1_question_5 = tk.Label(frame, text="5: Which of these is your favorite STEM subject?", font=("Arial", 12, "bold"))
    q_1_question_5.pack(side = TOP, anchor = W, padx = 10, pady = 8)
    for (text, value) in question_5.items():
        Radiobutton(frame, text = text, variable = v5, value = value).pack(side = TOP, ipady = 5, anchor = W)
    q_1_question_6 = tk.Label(frame, text="6: Where is your dream location to live?", font=("Arial", 12, "bold"))
    q_1_question_6.pack(side = TOP, anchor = W, padx = 10, pady = 8)
    for (text, value) in question_6.items():
        Radiobutton(frame, text = text, variable = v6, value = value).pack(side = TOP, ipady = 5, anchor = W)
    q_1_question_7 = tk.Label(frame, text="7: Which social media platform do you primarily use?", font=("Arial", 12, "bold"))
    q_1_question_7.pack(side = TOP, anchor = W, padx = 10, pady = 8)
    for (text, value) in question_7.items():
        Radiobutton(frame, text = text, variable = v7, value = value).pack(side = TOP, ipady = 5, anchor = W)
    q_1_question_8 = tk.Label(frame, text="8: How do you work on large projects?", font=("Arial", 12, "bold"))
    q_1_question_8.pack(side = TOP, anchor = W, padx = 10, pady = 8)
    for (text, value) in question_8.items():
        Radiobutton(frame, text = text, variable = v8, value = value).pack(side = TOP, ipady = 5, anchor = W)
    q_1_question_9 = tk.Label(frame, text="9: You just won the lottery, what's the first thing you do?", font=("Arial", 12, "bold"))
    q_1_question_9.pack(side = TOP, anchor = W, padx = 10, pady = 8)
    for (text, value) in question_9.items():
        Radiobutton(frame, text = text, variable = v9, value = value).pack(side = TOP, ipady = 5, anchor = W)
    q_1_question_10 = tk.Label(frame, text="10: How do you deal with stress?", font=("Arial", 12, "bold"))
    q_1_question_10.pack(side = TOP, anchor = W, padx = 10, pady = 8)
    for (text, value) in question_10.items():
        Radiobutton(frame, text = text, variable = v10, value = value).pack(side = TOP, ipady = 5, anchor = W)
    submit_btn = tk.Button(frame, text="Submit", command=calculate_score_one, font=("Arial", 14, "bold"))
    submit_btn.pack(side = TOP, padx = 10, pady = 12, anchor = W)


def open_quiz_two():
    quiz_two = tk.Toplevel()
    quiz_two.title('Which Stardew Valley Character Are You?')

    canvas = tk.Canvas(quiz_two, width=500, height=750)
    canvas.pack(side=LEFT, fill=BOTH, expand=True)

    scrollbar = ttk.Scrollbar(quiz_two, orient=VERTICAL, command=canvas.yview)
    scrollbar.pack(side=RIGHT, fill=Y)

    canvas.configure(yscrollcommand=scrollbar.set)

    frame = tk.Frame(canvas)
    canvas.create_window((0, 0), window=frame, anchor='nw')

    frame.bind('<Configure>', lambda e: canvas.configure(scrollregion=canvas.bbox('all')))

    q_2_question_1 = tk.Label(frame, text="1: Which color is most appealing to you?", font=("Arial", 12, "bold"))
    q_2_question_1.pack(side = TOP, anchor = W, padx = 10, pady = 8)
    for (text, value) in question_11.items():
        Radiobutton(frame, text = text, variable = v1, value = value).pack(side = TOP, ipady = 5, anchor = W)
    q_2_question_2 = tk.Label(frame, text="2: Which of these would you enjoy doing in your free time?", font=("Arial", 12, "bold"))
    q_2_question_2.pack(side = TOP, anchor = W, padx = 10, pady = 8)
    for (text, value) in question_12.items():
        Radiobutton(frame, text = text, variable = v2, value = value).pack(side = TOP, ipady = 5, anchor = W)
    q_2_question_3 = tk.Label(frame, text="3: Which of the following would you like to receive as a gift?", font=("Arial", 12, "bold"))
    q_2_question_3.pack(side = TOP, anchor = W, padx = 10, pady = 8)
    for (text, value) in question_13.items():
        Radiobutton(frame, text = text, variable = v3, value = value).pack(side = TOP, ipady = 5, anchor = W)
    q_2_question_4 = tk.Label(frame, text="4: Which sounds like the most pleasant day?", font=("Arial", 12, "bold"))
    q_2_question_4.pack(side = TOP, anchor = W, padx = 10, pady = 8)
    for (text, value) in question_14.items():
        Radiobutton(frame, text = text, variable = v4, value = value).pack(side = TOP, ipady = 5, anchor = W)
    q_2_question_5 = tk.Label(frame, text="5: What job sounds the most interesting to you?", font=("Arial", 12, "bold"))
    q_2_question_5.pack(side = TOP, anchor = W, padx = 10, pady = 8)
    for (text, value) in question_15.items():
        Radiobutton(frame, text = text, variable = v5, value = value).pack(side = TOP, ipady = 5, anchor = W)
    q_2_question_6 = tk.Label(frame, text="6: What's your favorite type of movie?", font=("Arial", 12, "bold"))
    q_2_question_6.pack(side = TOP, anchor = W, padx = 10, pady = 8)
    for (text, value) in question_16.items():
        Radiobutton(frame, text = text, variable = v6, value = value).pack(side = TOP, ipady = 5, anchor = W)
    q_2_question_7 = tk.Label(frame, text="7: What's your picturesque date?", font=("Arial", 12, "bold"))
    q_2_question_7.pack(side = TOP, anchor = W, padx = 10, pady = 8)
    for (text, value) in question_17.items():
        Radiobutton(frame, text = text, variable = v7, value = value).pack(side = TOP, ipady = 5, anchor = W)
    q_2_question_8 = tk.Label(frame, text="8: How would you like to start your morning?", font=("Arial", 12, "bold"))
    q_2_question_8.pack(side = TOP, anchor = W, padx = 10, pady = 8)
    for (text, value) in question_18.items():
        Radiobutton(frame, text = text, variable = v8, value = value).pack(side = TOP, ipady = 5, anchor = W)
    q_2_question_9 = tk.Label(frame, text="9: What's your primary goal?", font=("Arial", 12, "bold"))
    q_2_question_9.pack(side = TOP, anchor = W, padx = 10, pady = 8)
    for (text, value) in question_19.items():
        Radiobutton(frame, text = text, variable = v9, value = value).pack(side = TOP, ipady = 5, anchor = W)
    q_2_question_10 = tk.Label(frame, text="10: What would you like to wear most?", font=("Arial", 12, "bold"))
    q_2_question_10.pack(side = TOP, anchor = W, padx = 10, pady = 8)
    for (text, value) in question_20.items():
        Radiobutton(frame, text = text, variable = v10, value = value).pack(side = TOP, ipady = 5, anchor = W)
    submit_btn = tk.Button(frame, text="Submit", command=calculate_score_two, font=("Arial", 14, "bold"))
    submit_btn.pack(side = TOP, padx = 10, pady = 12, anchor = W)

def open_quiz_three():
    quiz_three = tk.Toplevel()
    quiz_three.title('Which Season Are You?')

    canvas = tk.Canvas(quiz_three, width=500, height=750)
    canvas.pack(side=LEFT, fill=BOTH, expand=True)

    scrollbar = ttk.Scrollbar(quiz_three, orient=VERTICAL, command=canvas.yview)
    scrollbar.pack(side=RIGHT, fill=Y)

    canvas.configure(yscrollcommand=scrollbar.set)

    frame = tk.Frame(canvas)
    canvas.create_window((0, 0), window=frame, anchor='nw')

    frame.bind('<Configure>', lambda e: canvas.configure(scrollregion=canvas.bbox('all')))

    q_3_question_1 = tk.Label(frame, text="1: What's your favorite holiday?", font=("Arial", 12, "bold"))
    q_3_question_1.pack(side = TOP, anchor = W, padx = 10, pady = 8)
    for (text, value) in question_21.items():
        Radiobutton(frame, text = text, variable = v1, value = value).pack(side = TOP, ipady = 5, anchor = W)
    q_3_question_2 = tk.Label(frame, text="2: What's your favorite movie/book genre?", font=("Arial", 12, "bold"))
    q_3_question_2.pack(side = TOP, anchor = W, padx = 10, pady = 8)
    for (text, value) in question_22.items():
        Radiobutton(frame, text = text, variable = v2, value = value).pack(side = TOP, ipady = 5, anchor = W)
    q_3_question_3 = tk.Label(frame, text="3: What's your biggest fear?", font=("Arial", 12, "bold"))
    q_3_question_3.pack(side = TOP, anchor = W, padx = 10, pady = 8)
    for (text, value) in question_23.items():
        Radiobutton(frame, text = text, variable = v3, value = value).pack(side = TOP, ipady = 5, anchor = W)
    q_3_question_4 = tk.Label(frame, text="4: If you had to choose, which animal would you turn into?", font=("Arial", 12, "bold"))
    q_3_question_4.pack(side = TOP, anchor = W, padx = 10, pady = 8)
    for (text, value) in question_24.items():
        Radiobutton(frame, text = text, variable = v4, value = value).pack(side = TOP, ipady = 5, anchor = W)
    q_3_question_5 = tk.Label(frame, text="5: Pick a fruit.", font=("Arial", 12, "bold"))
    q_3_question_5.pack(side = TOP, anchor = W, padx = 10, pady = 8)
    for (text, value) in question_25.items():
        Radiobutton(frame, text = text, variable = v5, value = value).pack(side = TOP, ipady = 5, anchor = W)
    q_3_question_6 = tk.Label(frame, text="6: At a buffet, what do you start with?", font=("Arial", 12, "bold"))
    q_3_question_6.pack(side = TOP, anchor = W, padx = 10, pady = 8)
    for (text, value) in question_26.items():
        Radiobutton(frame, text = text, variable = v6, value = value).pack(side = TOP, ipady = 5, anchor = W)
    q_3_question_7 = tk.Label(frame, text="7: You're stranded on a deserted island. What 1 item do you bring with you?", font=("Arial", 12, "bold"))
    q_3_question_7.pack(side = TOP, anchor = W, padx = 10, pady = 8)
    for (text, value) in question_27.items():
        Radiobutton(frame, text = text, variable = v7, value = value).pack(side = TOP, ipady = 5, anchor = W)
    q_3_question_8 = tk.Label(frame, text="8: What's your favorite snack?", font=("Arial", 12, "bold"))
    q_3_question_8.pack(side = TOP, anchor = W, padx = 10, pady = 8)
    for (text, value) in question_28.items():
        Radiobutton(frame, text = text, variable = v8, value = value).pack(side = TOP, ipady = 5, anchor = W)
    q_3_question_9 = tk.Label(frame, text="9: What's your favorite drink?", font=("Arial", 12, "bold"))
    q_3_question_9.pack(side = TOP, anchor = W, padx = 10, pady = 8)
    for (text, value) in question_29.items():
        Radiobutton(frame, text = text, variable = v9, value = value).pack(side = TOP, ipady = 5, anchor = W)
    q_3_question_10 = tk.Label(frame, text="10: What's your favorite time of day?", font=("Arial", 12, "bold"))
    q_3_question_10.pack(side = TOP, anchor = W, padx = 10, pady = 8)
    for (text, value) in question_30.items():
        Radiobutton(frame, text = text, variable = v10, value = value).pack(side = TOP, ipady = 5, anchor = W)
    submit_btn = tk.Button(frame, text="Submit", command=calculate_score_three, font=("Arial", 14, "bold"))
    submit_btn.pack(side = TOP, padx = 10, pady = 12, anchor = W)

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

# What fruit are you? quiz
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

# What stardew valley character are you? quiz
question_11 = {
    "Green" : "1", 
    "Black" : "2", 
    "Rainbow" : "3", 
    "Red" : "4"
}
question_12 = {
    "Throwing a football" : "1", 
    "Working on a motorcycle" : "2", 
    "Meditating" : "3", 
    "Tinkering" : "4"
}
question_13 = {
    "A nice meal" : "1", 
    "A frog" : "2", 
    "A rare gemstone" : "3", 
    "Batteries for you machines" : "4"
}
question_14 = {
    "A bright, sunny day" : "1", 
    "A rainy, gloomy day" : "2", 
    "Every day is pleasant" : "3", 
    "Doesn’t matter, you’ll stay inside anyway" : "4"
}
question_15 = {
    "Sports player" : "1", 
    "Computer Scientist" : "2", 
    "Tailor" : "3", 
    "Nurse" : "4"
}
question_16 = {
    "Sports" : "1", 
    "Horror" : "2", 
    "Hopeful" : "3", 
    "Docmuentory" : "4"
}
question_17 = {
    "Dinner at a nice restaurant" : "1", 
    "Going for a drive to nowhere" : "2", 
    "A night camping in the woods" : "3", 
    "Making something together" : "4"
}
question_18 = {
    "Start with a nice morning workout" : "1", 
    "Sleep in until noon" : "2", 
    "Yoga stretches" : "3", 
    "Read a book with your breakfast" : "4"
}
question_19 = {
    "Make it to pro level sports" : "1", 
    "Move to the big city" : "2", 
    "Enjoy time with your loved ones" : "3", 
    "Create something special" : "4"
}
question_20 = {
    "Varsity jacket and jeans" : "1", 
    "Black hoodie and sweat pants" : "2", 
    "Bright colorful unique outfit" : "3", 
    "Overalls and tee shirt" : "4"
}

# What season are you? quiz
question_21 = {
    "Christmas" : "1", 
    "Halloween" : "2", 
    "Easter" : "3", 
    "Your Birthday" : "4"
}
question_22 = {
    "Mystery" : "1", 
    "Horror" : "2", 
    "Comedy" : "3", 
    "Adventure" : "4"
}
question_23 = {
    "Failure" : "1", 
    "The Future" : "2", 
    "Large Animals" : "3", 
    "Heights" : "4"
}
question_24 = {
    "Salmon" : "1", 
    "Red Tailed Hawk" : "2", 
    "Tree Frog" : "3", 
    "Grizzly Bear" : "4"
}
question_25 = {
    "Banana" : "1", 
    "Tomato" : "2", 
    "Dragonfruit" : "3", 
    "Grapefruit" : "4"
}
question_26 = {
    "Look for something you’ve never tried before" : "1", 
    "Dessert because no one can tell you no anymore" : "2", 
    "Start with an appetizer salad" : "3", 
    "Target meats and proteins" : "4"
}
question_27 = {
    "A fire starter for warmth and cooking" : "1", 
    "A survival knife for food and tools" : "2", 
    "Magazine for entertainment" : "3", 
    "Your best friend for comradery" : "4"
}
question_28 = {
    "Chocolates" : "1", 
    "Pretzels" : "2", 
    "Peanut Butter Crackers" : "3", 
    "Fruity Candy" : "4"
}
question_29 = {
    "Water" : "1", 
    "Soda" : "2", 
    "Juice" : "3", 
    "Energy Drink" : "4"
}
question_30 = {
    "Night" : "1", 
    "Evening" : "2", 
    "Morning" : "3", 
    "Afternoon" : "4"
}

def calculate_score_one():
    score = 0
    score += int(v1.get()) + int(v2.get()) + int(v3.get()) + int(v4.get()) + int(v5.get()) + int(v6.get()) + int(v7.get()) + int(v8.get()) + int(v9.get()) + int(v10.get())
    if score >=10 and score <= 17:
        messagebox.showinfo("Result", "You are a Dragonfruit\n \nYou’re a people person. You spend as much time as you can talking to other people, gossiping, small talking, and general chatting.\nJobs that require people skills are built for you. Potential careers that match this might include: Event Planner, School Teacher, or a Sales Associate.")
    elif score >= 18 and score <= 24:
        messagebox.showinfo("Result", "You are a Tomato\n \nYou value a quiet life and only socialize with those you’re extremely close with. It takes a lot to get you out of your shell, but once you’re friends with someone you’re fiercely loyal.\nNice quiet jobs that need patience and consideration would be great for you. Some potential careers like a Librarian, Research Analyst, or Instructional Designer fit this.")
    elif score >= 25 and score <= 31:
        messagebox.showinfo("Result", "You are a Banana\n \nYou’re a kind soul who always puts others before yourself. You make an effort to get all other factors out of the way, so you can devote your time and energy to helping others.\nYou would find humanitarian work fulfilling. Jobs like Social Worker, Therapist, or Nonprofit worker, would fit this description.")
    else:
        messagebox.showinfo("Result", "You are a Grapefruit\n \nYou’re a very spontaneous person, when you see or hear about something that interests you, you act on it.\nJobs that give flexibility would be great for you. Jobs like Professor, Web Designer, and anything freelance would give you more flexibility to act on your whims.")

def calculate_score_two():
    score = 0
    score += int(v1.get()) + int(v2.get()) + int(v3.get()) + int(v4.get()) + int(v5.get()) + int(v6.get()) + int(v7.get()) + int(v8.get()) + int(v9.get()) + int(v10.get())
    if score >=10 and score <= 17:
        messagebox.showinfo("Result", "You are Alex!\n \nYou are a sporty physically inclined person that always watches their favorite team play on game day. You enjoy physical activity and stimulation above all else.\nWhile becoming a professional athlete is unlikely and unrealistic for many, there are still many sport related jobs. You could become a personal trainer, a sports statistician, or even an athletics scout.")
    elif score >= 18 and score <= 24:
        messagebox.showinfo("Result", "You are Sebastian!\n \nJust like Sebastian, you enjoy time to yourself, independence, and gloomy scenery. You don’t like other people imposing their thoughts and opinions on you.\nYou might prefer jobs that work behind the scenes, and don’t involve dealing with people. Like Sebastion, you may enjoy computer science, but there are other career paths that share this trait like staticians or archivists.")
    elif score >= 25 and score <= 31:
        messagebox.showinfo("Result", "You are Emily!\n \nYou walk your own path with no care what other people think about it. You enjoy the arts and freedom to do and make what you want.\nThere are lots of creative jobs that allow you to express yourself and have freedom. Whether it be as a traditional artist, an interior designer, or a graphic designer, you can express yourself and get paid to do so.")
    else:
        messagebox.showinfo("Result", "You are Maru!\n \nYou are naturally curious and want to learn as much as you can about a subject that interests you. You want to discover new things and contribute to the wealth of knowledge shared across the globe.\nDepending on what you find most interesting, there are lots of different jobs for making discoveries. Biologists, epidemiologists, and chemists all make new discoveries. There are even more research dependent jobs out there as well.")

def calculate_score_three():
    score = 0
    score += int(v1.get()) + int(v2.get()) + int(v3.get()) + int(v4.get()) + int(v5.get()) + int(v6.get()) + int(v7.get()) + int(v8.get()) + int(v9.get()) + int(v10.get())
    if score >=10 and score <= 17:
        messagebox.showinfo("Result", "Your season is Autumn!\n \nYou are cool and collected, logical, and may even enjoy getting into a little mischief. When you want to do something you act on it and make it happen, whether it be a professional endeavor or for fun.\nA career in logistics where you make decisions based on the resources and knowledge you have, would suit you well. ")
    elif score >= 18 and score <= 24:
        messagebox.showinfo("Result", "Your season is Winter!\n \nYou’re adventurous yet cautious. You take calculated risks, and never act rashly. You are always up to go somewhere new.\nJobs involving travel would quench your thirst for adventure. Some jobs like this include: Business Consultant, Travel Agent, and Language Teacher around the world.")
    elif score >= 25 and score <= 31:
        messagebox.showinfo("Result", "Your season is Spring!\n \nYou are very particular about how things happen, and when they happen. You like to be in control and struggle with happenings outside your control.\nJobs where you’re your own boss are best for you so you can decide how you operate. Jobs like Plumber, Tutor, Carpenter, and any other freelance work fits the bill.")
    else:
        messagebox.showinfo("Result", "Your season is Summer!\n \nYou’re a workaholic, when you set your mind to something it will happen. You maximize every part of your life to enjoy everything as much as possible.\nJobs that require planning and management would fit you the best. Jobs like General Manager, Operations Manager, and Business Analyst would fit you well.")

root.geometry('500x250')
choose_quiz_label = tk.Label(root, text='Choose a quiz to take:', font=("Arial", 16, "bold"))
choose_quiz_label.pack(pady=20)
quiz_one_button = tk.Button(root, text='Which Fruit Are You?', command=open_quiz_one, font=("Arial", 14, "bold"))
quiz_one_button.pack(pady=10)
quiz_two_button = tk.Button(root, text='Which Stardew Valley Character Are You?', command=open_quiz_two, font=("Arial", 14, "bold"))
quiz_two_button.pack(pady=10)
quiz_three_button = tk.Button(root, text='Which Season Are You?', command=open_quiz_three, font=("Arial", 14, "bold"))
quiz_three_button.pack(pady=10)

root.mainloop()
