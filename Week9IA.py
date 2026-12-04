import tkinter as tk

# Initialize global variable
expression = ""

def press(char):
    global expression
    expression = expression + str(char)
    input_text.set(expression)

# KEY IDEA • Pass the function name, not a function call, to command.
# Below are the callback functions for the buttons
def click_7(): press(7)
def click_8(): press(8)
def click_9(): press(9)
def click_4(): press(4)
def click_5(): press(5)
def click_6(): press(6)
def click_1(): press(1)
def click_2(): press(2)
def click_3(): press(3)
def click_0(): press(0)
def click_div(): press("/")
def click_mul(): press("*")
def click_sub(): press("-")
def click_add(): press("+")
def click_dot(): press(".")

def btn_clear():
    global expression
    expression = ""
    input_text.set("")

def btn_equal():
    global expression
    result = str(eval(expression))
    input_text.set(result)
    expression = result

# Create the main application window
window = tk.Tk()
window.title("Calculator")
window.geometry("400x350")
window.resizable(False, False)

# Track values dynamically using a StringVar
input_text = tk.StringVar()

# Create a Frame widget for the display
input_frame = tk.Frame(window, width=312, height=50, bd=0, highlightbackground="black", highlightthickness=1)
input_frame.pack(side=tk.TOP)

# Create an Entry widget inside the Frame
input_field = tk.Entry(input_frame, font=('Arial', 18, 'bold'), textvariable=input_text, width=50, bg="#eee", bd=0, justify=tk.RIGHT)
input_field.pack(ipady=10)

# Create a Frame widget for the buttons
button_frame = tk.Frame(window, width=312, height=272.5, bg="grey")
button_frame.pack()

# Row 0
btn_c = tk.Button(button_frame, text="C", fg="black", width=21, height=3, bd=0, bg="#eee", cursor="hand2", command=btn_clear)
btn_c.grid(row=0, column=0, columnspan=3, padx=1, pady=1)

btn_div = tk.Button(button_frame, text="/", fg="black", width=7, height=3, bd=0, bg="#fff", cursor="hand2", command=click_div)
btn_div.grid(row=0, column=3, padx=1, pady=1)

# Row 1
btn_7 = tk.Button(button_frame, text="7", fg="black", width=7, height=3, bd=0, bg="#fff", cursor="hand2", command=click_7)
btn_7.grid(row=1, column=0, padx=1, pady=1)

btn_8 = tk.Button(button_frame, text="8", fg="black", width=7, height=3, bd=0, bg="#fff", cursor="hand2", command=click_8)
btn_8.grid(row=1, column=1, padx=1, pady=1)

btn_9 = tk.Button(button_frame, text="9", fg="black", width=7, height=3, bd=0, bg="#fff", cursor="hand2", command=click_9)
btn_9.grid(row=1, column=2, padx=1, pady=1)

btn_mul = tk.Button(button_frame, text="*", fg="black", width=7, height=3, bd=0, bg="#fff", cursor="hand2", command=click_mul)
btn_mul.grid(row=1, column=3, padx=1, pady=1)

# Row 2
btn_4 = tk.Button(button_frame, text="4", fg="black", width=7, height=3, bd=0, bg="#fff", cursor="hand2", command=click_4)
btn_4.grid(row=2, column=0, padx=1, pady=1)

btn_5 = tk.Button(button_frame, text="5", fg="black", width=7, height=3, bd=0, bg="#fff", cursor="hand2", command=click_5)
btn_5.grid(row=2, column=1, padx=1, pady=1)

btn_6 = tk.Button(button_frame, text="6", fg="black", width=7, height=3, bd=0, bg="#fff", cursor="hand2", command=click_6)
btn_6.grid(row=2, column=2, padx=1, pady=1)

btn_sub = tk.Button(button_frame, text="-", fg="black", width=7, height=3, bd=0, bg="#fff", cursor="hand2", command=click_sub)
btn_sub.grid(row=2, column=3, padx=1, pady=1)

# Row 3
btn_1 = tk.Button(button_frame, text="1", fg="black", width=7, height=3, bd=0, bg="#fff", cursor="hand2", command=click_1)
btn_1.grid(row=3, column=0, padx=1, pady=1)

btn_2 = tk.Button(button_frame, text="2", fg="black", width=7, height=3, bd=0, bg="#fff", cursor="hand2", command=click_2)
btn_2.grid(row=3, column=1, padx=1, pady=1)

btn_3 = tk.Button(button_frame, text="3", fg="black", width=7, height=3, bd=0, bg="#fff", cursor="hand2", command=click_3)
btn_3.grid(row=3, column=2, padx=1, pady=1)

btn_add = tk.Button(button_frame, text="+", fg="black", width=7, height=3, bd=0, bg="#fff", cursor="hand2", command=click_add)
btn_add.grid(row=3, column=3, padx=1, pady=1)

# Row 4
btn_0 = tk.Button(button_frame, text="0", fg="black", width=21, height=3, bd=0, bg="#fff", cursor="hand2", command=click_0)
btn_0.grid(row=4, column=0, columnspan=2, padx=1, pady=1)

btn_dot = tk.Button(button_frame, text=".", fg="black", width=7, height=3, bd=0, bg="#fff", cursor="hand2", command=click_dot)
btn_dot.grid(row=4, column=2, padx=1, pady=1)

btn_equal_btn = tk.Button(button_frame, text="=", fg="black", width=7, height=3, bd=0, bg="#fe9037", cursor="hand2", command=btn_equal)
btn_equal_btn.grid(row=4, column=3, padx=1, pady=1)

# Start the main event loop
window.mainloop()