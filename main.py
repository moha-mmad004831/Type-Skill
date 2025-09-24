from tkinter import *

text= r"""Python is a high-level, general-purpose programming language.
 Its design philosophy emphasizes code readability with the use of significant indentation.
  Python is dynamically type-checked and garbage-collected."""
text_list= text.split(" ")


def cal():
    correct_words= [word for word in entry.get().split() if word in text_list]
    label_correct_words.config(text=f"correct words you entered: {" ".join(correct_words)}")
    window.after_cancel(t)

def show_time(count):
    count -= 1
    if count > 0:
        label_time.config(text= count)
        window.after(1000, show_time, count)

window= Tk()
window.config(padx= 70, pady= 70)

label_text= Label(text= text)
label_text.grid(column= 0, row= 0)

label_time= Label(text="0")
label_time.grid(column= 0, row= 1)

entry= Entry()
entry.focus()
entry.grid(column= 0, row= 2)

label_correct_words= Label(text="")
label_correct_words.grid(column= 0, row= 3)

show_time(10)
t= window.after(10000, cal)

window.mainloop()