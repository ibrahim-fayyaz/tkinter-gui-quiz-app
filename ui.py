from tkinter import *

from quiz_brain import QuizBrain

THEME_COLOR = "#375362"

class QuizInterface:

    def __init__(self , quiz_brain : QuizBrain): #Ensure datatype
        self.quiz = quiz_brain
        self.window = Tk()
        self.window.title("Quizzer")
        self.window.config(padx= 20 , pady= 20 , bg= THEME_COLOR)

        self.score_label = Label(text="Score: 0" , fg="white" , bg= THEME_COLOR , highlightthickness=0)
        self.score_label.grid(row=0 , column=1)


        self.canvas = Canvas(width=300, height=250 , highlightthickness=0 , bg="white")
        self.question_text = self.canvas.create_text(
            150,
            125,
            width= 200,
            text="Some Question Text",
            fill=THEME_COLOR,
            font=("Arial" , 20 , "italic")
        )
        self.canvas.grid(row= 1 , column= 0 , columnspan= 2 ,pady=50)

        t_img = PhotoImage(file="images/true.png")
        self.correct_button = Button(highlightthickness=0, command=self.true_pressed, image=t_img, pady=20, padx=20)
        self.correct_button.grid(row=2, column=0)

        f_img = PhotoImage(file="images/false.png")
        self.incorrect_button = Button(highlightthickness=0, command=self.false_pressed, image=f_img, pady=20, padx=20)
        self.incorrect_button.grid(row=2, column=1)

        self.get_new_question()

        self.window.mainloop()

    def get_new_question(self):
        self.canvas.config(bg="white")
        self.score_label.config(text=f"Score: {self.quiz.score}")
        if self.quiz.still_has_questions():
            q_text = self.quiz.next_question()
            self.canvas.itemconfig(self.question_text , text=q_text)
        else:
            self.canvas.itemconfig(self.question_text , text= "You have reached the end of the questions")
            self.correct_button.config(state="disabled")
            self.incorrect_button.config(state="disabled")

    def true_pressed(self):
        is_right = self.quiz.check_answer("True")
        self.give_feedback(is_right)

    def false_pressed(self):
        is_right = self.quiz.check_answer("False")
        self.give_feedback(is_right)

    def give_feedback(self , is_right):
        if is_right:
            self.canvas.config(bg="green")
        else:
            self.canvas.config(bg="red")
        self.window.after(1000, self.get_new_question)





