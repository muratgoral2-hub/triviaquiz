from tkinter import *
from quiz_brain import QuizBrain

THEME_COLOR = "#375362"

class QuizInterface:
    def __init__(self, quiz_brain: QuizBrain):
        self.quiz = quiz_brain  
        self.window = Tk()
        self.window.title("Quizzler")
        self.window.geometry("350x500")
        self.window.configure(background=THEME_COLOR)

        self.window.rowconfigure(0, weight=1)
        self.window.rowconfigure(1, weight=2)
        self.window.rowconfigure(2, weight=3)
        self.window.columnconfigure(0, weight=1)
        self.window.columnconfigure(1, weight=1)


        self.score_label = Label(self.window, text="Score: 0", fg="white", bg=THEME_COLOR)
        self.score_label.grid(row=0, column=1, sticky=E)


        self.canvas_widget = Canvas(self.window, width=300, height=250, bg="white")
        self.canvas_widget.grid(row=1, column=0, columnspan=2, padx=20, pady=5)

        self.question_text = self.canvas_widget.create_text(
            150, 125,
            text="",
            width=280,
            font=("Arial", 14, "bold"),
            fill="black"
        )

        self.button()
        self.get_next_question()
        self.window.mainloop()

    def button(self):

        self.true_img = PhotoImage(file="images/true.png")
        self.true_button = Button(
            self.window,
            image=self.true_img,
            command=lambda: self.check_answer("True"),
            bg=THEME_COLOR,
            borderwidth=0
        )
        self.true_button.image = self.true_img
        self.true_button.grid(row=2, column=0, padx=3, pady=10)


        self.false_img = PhotoImage(file="images/false.png")
        self.false_button = Button(
            self.window,
            image=self.false_img,
            command=lambda: self.check_answer("False"),
            bg=THEME_COLOR,
            borderwidth=0
        )
        self.false_button.image = self.false_img
        self.false_button.grid(row=2, column=1, padx=6, pady=10)

    def get_next_question(self):
        if self.quiz.still_has_questions():
            q_text = self.quiz.next_question()
            import html
            q_text = html.unescape(q_text)
            self.canvas_widget.itemconfig(self.question_text, text=q_text)
        else:
            self.canvas_widget.itemconfig(self.question_text, text="Quiz bitti!")
            self.true_button.config(state="disabled")
            self.false_button.config(state="disabled")

    def check_answer(self, user_answer):
        correct = self.quiz.check_answer(user_answer)
        if correct:
            print("Correct")

            self.canvas_widget.config(bg="green")
        else:
            print("Incorrect")
            self.canvas_widget.config(bg="red")

        self.score_label.config(text=f"Score: {self.quiz.score}")

        self.window.after(1000, self.reset_canvas_color)
        self.window.after(1000, self.get_next_question)

    def reset_canvas_color(self):
        self.canvas_widget.config(bg="white")