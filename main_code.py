import tkinter as tk
from tkinter import *
from tkinter import ttk
from tkinter import messagebox
from tkinter.ttk import *

root = tk.Tk()
root.title('Menu')

#function to create quiz windows, takes in questions and options list as well as which quiz number it is in order to form the window
def create_quiz(title: str, questions: list, options: list, quiz_num: int):
    quiz = tk.Toplevel()
    quiz.title(title)

    canvas = tk.Canvas(quiz, width=500, height=750)
    canvas.pack(side=LEFT, fill=BOTH, expand=True)

    scrollbar = ttk.Scrollbar(quiz, orient=VERTICAL, command=canvas.yview)
    scrollbar.pack(side=RIGHT, fill=Y)

    canvas.configure(yscrollcommand=scrollbar.set)

    frame = tk.Frame(canvas)
    canvas.create_window((0, 0), window=frame, anchor='nw')

    frame.bind('<Configure>', lambda e: canvas.configure(scrollregion=canvas.bbox('all')))

    var_list = [StringVar(value=None) for _ in range(len(questions))]

    for i in range(len(questions)):
        var_list[i] = add_question(frame, f"{i+1}: {questions[i]}", options[i], var_list[i])

    submit_btn = tk.Button(frame, text="Submit", command=lambda: calculate_score(var_list, quiz_num), font=("Arial", 14, "bold"))
    submit_btn.pack(side = TOP, padx = 10, pady = 12, anchor = W)

#function to create questions, takes in question list and dictionary to assign radio button options for each which add to variables that we can use later for determining personality and things
def add_question(frame, question_text: str, question_dict: dict, variable: StringVar):
    question_label = tk.Label(frame, text=question_text, font=("Arial", 12, "bold"))
    question_label.pack(side=TOP, anchor=W, padx=10, pady=8)
    for (text, value) in question_dict.items():
        Radiobutton(frame, text=text, variable=variable, value=value).pack(side=TOP, ipady=5, anchor=W)
    return variable 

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

quiz_one_questions = ["What fruit are you?" , "How would you like to spend a day off?", "What trait is most important to you?", "Pick a season:", "Which of these is your favorite STEM subject?", "Where's your dream location to live?", "What social media do you primarily use?", "How do you work on large projects?", "You just wonthe lotter, what's the first thing you do?", "How do you deal with stress?"]
quiz_one_options = [question_1, question_2, question_3, question_4, question_5, question_6, question_7, question_8, question_9, question_10]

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

quiz_two_questions = ["Which color is most appealing to you?", "Which of these would you enjoy doing in your free time?", "Which of the following would you like to recieve as a gift the most?", "Which sounds like the most pleasant day?", "What job sounds the most interesting to you?", "What's your favorite type of movie?", "What's your picturesque date?", "How would you like to start your morning?", "What's your primary goal?", "What would you like to wear most?"]
quiz_two_options = [question_11, question_12, question_13, question_14, question_15, question_16, question_17, question_18, question_19, question_20]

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

quiz_three_questions = ["What's your favorite holiday?", "What's your favorite movie/book genre?", "What's your biggest fear?", "If you had to choose, which animal would you turn into?", "Pick a fruit:", "At a buffet, what do you start with?", "You're stranded on a deserted island. What 1 item do you bring with you?", "What's your favorite snack?", "What's your favorite drink?", "What's your favorite time of day?"]
quiz_three_options = [question_21, question_22, question_23, question_24, question_25, question_26, question_27, question_28, question_29, question_30]

#takes variables from one of 3 quizzes and sums them, finds what range the total falls into and gives you a blurb based on that personality
def calculate_score(var_list, quiz_num):
    score = 0
    for var in var_list:
        score += int(var.get())

    if(quiz_num == 1):
        if score >=10 and score <= 17:
            messagebox.showinfo("Result", "You are a Dragonfruit\n \nYou’re a people person. You spend as much time as you can talking to other people, gossiping, small talking, and general chatting.\nJobs that require people skills are built for you. Potential careers that match this might include: Event Planner, School Teacher, or a Sales Associate.")
        elif score >= 18 and score <= 24:
            messagebox.showinfo("Result", "You are a Tomato\n \nYou value a quiet life and only socialize with those you’re extremely close with. It takes a lot to get you out of your shell, but once you’re friends with someone you’re fiercely loyal.\nNice quiet jobs that need patience and consideration would be great for you. Some potential careers like a Librarian, Research Analyst, or Instructional Designer fit this.")
        elif score >= 25 and score <= 31:
            messagebox.showinfo("Result", "You are a Banana\n \nYou’re a kind soul who always puts others before yourself. You make an effort to get all other factors out of the way, so you can devote your time and energy to helping others.\nYou would find humanitarian work fulfilling. Jobs like Social Worker, Therapist, or Nonprofit worker, would fit this description.")
        else:
            messagebox.showinfo("Result", "You are a Grapefruit\n \nYou’re a very spontaneous person, when you see or hear about something that interests you, you act on it.\nJobs that give flexibility would be great for you. Jobs like Professor, Web Designer, and anything freelance would give you more flexibility to act on your whims.")
    elif(quiz_num == 2):
        if score >=10 and score <= 17:
            messagebox.showinfo("Result", "You are Alex!\n \nYou are a sporty physically inclined person that always watches their favorite team play on game day. You enjoy physical activity and stimulation above all else.\nWhile becoming a professional athlete is unlikely and unrealistic for many, there are still many sport related jobs. You could become a personal trainer, a sports statistician, or even an athletics scout.")
        elif score >= 18 and score <= 24:
            messagebox.showinfo("Result", "You are Sebastian!\n \nJust like Sebastian, you enjoy time to yourself, independence, and gloomy scenery. You don’t like other people imposing their thoughts and opinions on you.\nYou might prefer jobs that work behind the scenes, and don’t involve dealing with people. Like Sebastion, you may enjoy computer science, but there are other career paths that share this trait like staticians or archivists.")
        elif score >= 25 and score <= 31:
            messagebox.showinfo("Result", "You are Emily!\n \nYou walk your own path with no care what other people think about it. You enjoy the arts and freedom to do and make what you want.\nThere are lots of creative jobs that allow you to express yourself and have freedom. Whether it be as a traditional artist, an interior designer, or a graphic designer, you can express yourself and get paid to do so.")
        else:
            messagebox.showinfo("Result", "You are Maru!\n \nYou are naturally curious and want to learn as much as you can about a subject that interests you. You want to discover new things and contribute to the wealth of knowledge shared across the globe.\nDepending on what you find most interesting, there are lots of different jobs for making discoveries. Biologists, epidemiologists, and chemists all make new discoveries. There are even more research dependent jobs out there as well.")
    elif(quiz_num == 3):
        if score >=10 and score <= 17:
            messagebox.showinfo("Result", "Your season is Autumn!\n \nYou are cool and collected, logical, and may even enjoy getting into a little mischief. When you want to do something you act on it and make it happen, whether it be a professional endeavor or for fun.\nA career in logistics where you make decisions based on the resources and knowledge you have, would suit you well. ")
        elif score >= 18 and score <= 24:
            messagebox.showinfo("Result", "Your season is Winter!\n \nYou’re adventurous yet cautious. You take calculated risks, and never act rashly. You are always up to go somewhere new.\nJobs involving travel would quench your thirst for adventure. Some jobs like this include: Business Consultant, Travel Agent, and more.")
        elif score >= 25 and score <= 31:
            messagebox.showinfo("Result", "Your season is Spring!\n \nYou are a very creative person who enjoys expressing yourself through art, music, or writing. You are always looking for new ways to express yourself.\nCreative jobs that allow you to express yourself would be great for you. Jobs like Graphic Designer, Musician, or Writer would fit this description.")
        else:
            messagebox.showinfo("Result", "Your season is Summer!\n \nYou are a very social person who enjoys being around other people. You are always looking for new experiences and adventures.\nJobs that involve working with people would be great for you. Jobs like Event Planner, Tour Guide, or Teacher would fit this description.")

#initialize menu window
root.geometry('500x250')
choose_quiz_label = tk.Label(root, text='Choose a quiz to take:', font=("Arial", 16, "bold"))
choose_quiz_label.pack(pady=20)
quiz_one_button = tk.Button(root, text='Which Fruit Are You?', command=lambda: create_quiz("What Fruit Are You?", quiz_one_questions, quiz_one_options, 1), font=("Arial", 14, "bold"))
quiz_one_button.pack(pady=10)
quiz_two_button = tk.Button(root, text='Which Stardew Valley Character Are You?', command=lambda: create_quiz("Which Stardew Valley Character Are You?", quiz_two_questions, quiz_two_options, 2), font=("Arial", 14, "bold"))
quiz_two_button.pack(pady=10)
quiz_three_button = tk.Button(root, text='Which Season Are You?', command=lambda: create_quiz("Which Season Are You?", quiz_three_questions, quiz_three_options, 3), font=("Arial", 14, "bold"))
quiz_three_button.pack(pady=10)

root.mainloop()
