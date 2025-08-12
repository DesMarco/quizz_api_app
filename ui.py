from tkinter import *
import random
import pandas as pd
from quiz_brain import QuizBrain

THEME_COLOR = "#375362"

class QuizzInterface():
    def __init__(self, quiz_brain: QuizBrain):
        self.quiz = quiz_brain
        self.window = Tk()
        self.window.geometry("380x450")
        self.window.title("QUIZZ APP")
        self.window.config(padx=20, pady=20, bg=THEME_COLOR)
        true_image = PhotoImage(file="images/true.png")
        false_image = PhotoImage(file="images/false.png")
        self.true_button = Button(image = true_image, width=75, height=75, command=self.check_true)
        self.true_button.grid(column=0, row=2, padx=20, pady=20)
        self.false_button = Button(image = false_image, width=75, height=75, command=self.check_false)
        self.false_button.grid(column=1, row=2, padx=20, pady=20)
        self.canvas = Canvas(width=300, height=250, highlightthickness=0)
        #card_image = ui2.create_image(400, 263, image=front_img)
        self.canvas_text = self.canvas.create_text(150, 125, text="Here goes the text fasdddddddasddasdasd", fill=THEME_COLOR, font=("Ariel", 15, "italic"), width=275)
        #word_text = ui2.create_text(400, 263, text="", font=("Ariel", 40, "bold"))
        self.canvas.config(bg="white")
        self.canvas.grid(column=0, row=1, columnspan=2, padx=20, pady=20)
        self.score_label = Label(text=f"Score: {self.quiz.score}/{self.quiz.question_number}", fg="white")
        self.score_label.grid(column=1, row=0)
        self.score_label.config(bg=THEME_COLOR)

        self.get_next_question()





        self.window.mainloop()

    def get_next_question(self):
        q_text= self.quiz.next_question()
        self.canvas.itemconfig(self.canvas_text, text = q_text)

    def check_true(self):
        self.quiz.check_answer("True")
        self.get_next_question()
        self.score_label.config(text=f"Score: {self.quiz.score}/{self.quiz.question_number}")


    def check_false(self):
        self.quiz.check_answer("False")
        self.get_next_question()
        self.score_label.config(text=f"Score: {self.quiz.score}/{self.quiz.question_number}")




