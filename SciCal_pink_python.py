from tkinter import *
import math

# ================== WINDOW SETUP ==================
root = Tk()
root.title("Calculator")
root.resizable(False, False)
root.geometry("438x573+460+40")

# ================== FRAMES ==================
coverFrame = Frame(root, bd=20, pady=2, relief=RIDGE)
coverFrame.grid()

coverMainFrame = Frame(coverFrame, bd=10, pady=2, bg='pink', relief=RIDGE)
coverMainFrame.grid()

MainFrame = Frame(coverMainFrame, bd=5, pady=2, relief=RIDGE)
MainFrame.grid()

# ================== CALCULATOR CLASS ==================
class Calculator:
    def __init__(self):
        self.total = 0
        self.current = "0"
        self.input_value = True
        self.check_sum = False
        self.op = ""
        self.result = False

    def display(self, value):
        entDisplay.delete(0, END)
        entDisplay.insert(0, value)

    def numberEnter(self, num):
        self.result = False
        if self.input_value:
            self.current = str(num)
            self.input_value = False
        else:
            if num == "." and "." in self.current:
                return
            self.current += str(num)
        self.display(self.current)

    def sum_of_total(self):
        self.result = True
        self.current = float(self.current)
        if self.check_sum:
            self.valid_function()
        else:
            self.total = self.current
        self.display(self.total)

    def valid_function(self):
        if self.op == "add":
            self.total += self.current
        elif self.op == "sub":
            self.total -= self.current
        elif self.op == "mul":
            self.total *= self.current
        elif self.op == "div":
            self.total /= self.current
        elif self.op == "mod":
            self.total %= self.current

        self.input_value = True
        self.check_sum = False
        self.display(self.total)

    def operation(self, op):
        self.current = float(self.current)
        if self.check_sum:
            self.valid_function()
        else:
            self.total = self.current
        self.input_value = True
        self.check_sum = True
        self.op = op
        self.result = False

    def backspace(self):
        text = entDisplay.get()
        if len(text) > 1:
            self.current = text[:-1]
        else:
            self.current = "0"
            self.input_value = True
        self.display(self.current)

    def Clear_Entry(self):
        self.current = "0"
        self.input_value = True
        self.display(self.current)

    def all_Clear_Entry(self):
        self.Clear_Entry()
        self.total = 0

    def mathsPM(self):
        self.current = str(-float(entDisplay.get()))
        self.display(self.current)

    def squared(self):
        self.current = str(math.sqrt(float(entDisplay.get())))
        self.display(self.current)

    def sin(self):
        self.current = str(math.sin(math.radians(float(entDisplay.get()))))
        self.display(self.current)

    def cos(self):
        self.current = str(math.cos(math.radians(float(entDisplay.get()))))
        self.display(self.current)

    def tan(self):
        self.current = str(math.tan(math.radians(float(entDisplay.get()))))
        self.display(self.current)

# ================== DISPLAY ==================
added_value = Calculator()

entDisplay = Entry(MainFrame, font=('times new roman', 18, 'bold'),
                   bd=14, width=26, bg='pink', justify=RIGHT)
entDisplay.grid(row=0, column=0, columnspan=4, pady=1)
entDisplay.insert(0, "0")

# ================== NUMBER BUTTONS ==================
numberpad = "789456123"
i = 0

for j in range(3, 6):
    for k in range(3):
        Button(MainFrame, width=6, height=2,
               font=('times new roman', 16, 'bold'),
               bd=4, text=numberpad[i],
               command=lambda x=numberpad[i]: added_value.numberEnter(x)
               ).grid(row=j, column=k, pady=1)
        i += 1

# ================== FUNCTION BUTTONS ==================
Button(MainFrame, text="←", width=6, height=2,
       font=('times new roman', 16, 'bold'),
       bd=4, bg='pink', command=added_value.backspace).grid(row=1, column=0)

Button(MainFrame, text="C", width=6, height=2,
       font=('times new roman', 16, 'bold'),
       bd=4, bg='pink', command=added_value.Clear_Entry).grid(row=1, column=1)

Button(MainFrame, text="CE", width=6, height=2,
       font=('times new roman', 16, 'bold'),
       bd=4, bg='pink', command=added_value.all_Clear_Entry).grid(row=1, column=2)

Button(MainFrame, text="±", width=6, height=2,
       font=('times new roman', 16, 'bold'),
       bd=4, bg='pink', command=added_value.mathsPM).grid(row=1, column=3)

Button(MainFrame, text="√", width=6, height=2,
       font=('times new roman', 16, 'bold'),
       bd=4, bg='pink', command=added_value.squared).grid(row=2, column=0)

Button(MainFrame, text="Cos", width=6, height=2,
       font=('times new roman', 16, 'bold'),
       bd=4, bg='pink', command=added_value.cos).grid(row=2, column=1)

Button(MainFrame, text="Tan", width=6, height=2,
       font=('times new roman', 16, 'bold'),
       bd=4, bg='pink', command=added_value.tan).grid(row=2, column=2)

Button(MainFrame, text="Sin", width=6, height=2,
       font=('times new roman', 16, 'bold'),
       bd=4, bg='pink', command=added_value.sin).grid(row=2, column=3)

# ================== OPERATORS ==================
Button(MainFrame, text="+", width=6, height=2,
       font=('times new roman', 16, 'bold'),
       bd=4, bg='pink',
       command=lambda: added_value.operation("add")).grid(row=3, column=3)

Button(MainFrame, text="-", width=6, height=2,
       font=('times new roman', 16, 'bold'),
       bd=4, bg='pink',
       command=lambda: added_value.operation("sub")).grid(row=4, column=3)

Button(MainFrame, text="*", width=6, height=2,
       font=('times new roman', 16, 'bold'),
       bd=4, bg='pink',
       command=lambda: added_value.operation("mul")).grid(row=5, column=3)

Button(MainFrame, text="÷", width=6, height=2,
       font=('times new roman', 16, 'bold'),
       bd=4, bg='pink',
       command=lambda: added_value.operation("div")).grid(row=6, column=3)

Button(MainFrame, text="0", width=6, height=2,
       font=('times new roman', 16, 'bold'),
       bd=4, bg='pink',
       command=lambda: added_value.numberEnter(0)).grid(row=6, column=0)

Button(MainFrame, text=".", width=6, height=2,
       font=('times new roman', 16, 'bold'),
       bd=4, bg='pink',
       command=lambda: added_value.numberEnter(".")).grid(row=6, column=1)

Button(MainFrame, text="=", width=6, height=2,
       font=('times new roman', 16, 'bold'),
       bd=4, bg='pink',
       command=added_value.sum_of_total).grid(row=6, column=2)

# ================== RUN ==================
root.mainloop()
