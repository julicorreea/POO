import tkinter as tk
import random

class SimonGame:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Simon Game")
        self.frame = tk.Frame(self.root)
        self.frame.pack()
        self.buttons = []
        self.colors = ["red", "green", "blue", "yellow"]
        self.sequence = []
        self.user_sequence = []
        self.score = 0
        self.high_score = 0

        for i in range(4):
            button = tk.Button(self.frame, width=10, height=5, bg=self.colors[i], command=lambda i=i: self.click(i))
            button.grid(row=0, column=i)
            self.buttons.append(button)

        self.play_button = tk.Button(self.frame, text="Play", command=self.play)
        self.play_button.grid(row=1, column=0, columnspan=4)

        self.score_label = tk.Label(self.frame, text="Score: 0")
        self.score_label.grid(row=2, column=0, columnspan=4)

        self.high_score_label = tk.Label(self.frame, text="High Score: 0")
        self.high_score_label.grid(row=3, column=0, columnspan=4)

    def play(self):
        self.sequence = []
        self.user_sequence = []
        self.score = 0
        self.score_label['text'] = "Score: 0"
        for i in range(1):
            self.sequence.append(random.randint(0, 3))
        self.flash_sequence()

    def flash_sequence(self):
        self.flash_index = 0
        self.flash_timer()

    def flash_timer(self):
        if self.flash_index < len(self.sequence):
            i = self.sequence[self.flash_index]
            self.buttons[i].config(relief="sunken")
            self.root.update()
            self.root.after(500, lambda: self.buttons[i].config(relief="raised"))
            self.root.after(1000, self.flash_timer)
            self.flash_index += 1

    def click(self, i):
        self.user_sequence.append(i)
        if self.user_sequence[-1]!= self.sequence[len(self.user_sequence) - 1]:
            self.game_over()
        elif len(self.user_sequence) == len(self.sequence):
            if self.user_sequence == self.sequence:
                self.score += 1
                self.score_label['text'] = "Score: " + str(self.score)
                self.sequence.append(random.randint(0, 3))
                self.user_sequence = []
                self.flash_sequence()
            else:
                self.game_over()

    def game_over(self):
        if self.score > self.high_score:
            self.high_score = self.score
            self.high_score_label['text'] = "High Score: " + str(self.high_score)
        self.score_label['text'] = "Game Over! Score: " + str(self.score)

    def run(self):
        self.root.mainloop()

if __name__ == "__main__":
    game = SimonGame()
    game.run()