from tkinter import *

window = Tk()
window.wm_title("Calculator")


def action(p):
    print(int(p))
    e2.insert(END,p)

def clear():
    e1.delete(0,END)
    e2.delete(0,END)
p = ['*','+','/','-']

var1 = StringVar()
e1 = Entry(window,textvariable=var1)
e1.grid(row=0,column=1,columnspan=20)
var2 = StringVar()
e2 = Entry(window,textvariable=var2)
e2.grid(row=0,column=15,columnspan=20)



m = 0
for s in p:
    b = Button(window, text=str(s), bg='white',border='4')
    m += 1
    b.grid(row=6,column=m-1)

for i in range(0,10):
    b1 = Button(window, text=str(i), command=action(i),bg="blue")
    if i <= 3:
       b1.grid(row=3,column=i)
    elif i >3 and i <= 6:
        b1.grid(row=4,column=i-4)
    else:
        b1.grid(row=5,column=i-7)
    
ebut = Button(window,text='=', bg='green')
ebut.grid(row=5,column=3)
cbut = Button(window,text='C',command=clear,bg='yellow')
cbut.grid(row=4, column=3)


window.mainloop()
'''
def multiply():
    e3.delete(0,END)
    v1 = float(var1.get())
    v2 = float(var2.get())
    ans = v1 * v2
    e3.insert(END,ans)
    e1.delete(0,END)
    e2.delete(0,END)

def add():
    e3.delete(0,END)
    v1 = float(var1.get())
    v2 = float(var2.get())
    ans = v1 + v2
    e3.insert(END,ans)
    e2.delete(0,END)
    e1.delete(0,END)

def subtract():
    e3.delete(0,END)
    v1 = float(var1.get())
    v2 = float(var2.get())
    ans = v1 - v2
    e3.insert(END,ans)
    e2.delete(0,END)
    e1.delete(0,END)

def divide():
    e3.delete(0,END)
    v1 = float(var1.get())
    v2 = float(var2.get())
    ans = v1 // v2
    e3.insert(END,ans)
    e2.delete(0,END)
    e1.delete(0,END)




b1 = Button(window, text="*",command=multiply,bg="blue")
b1.grid(row=1,column=1)
b2 = Button(window, text="+", command=add, bg="blue")
b2.grid(row=1,column=3)
b3 = Button(window, text="-",command=subtract, bg="blue")
b3.grid(row=2,column=1)
b4 = Button(window, text="/",command=divide, bg="blue")
b4.grid(row=2,column=3)

var1 = StringVar()
e1 = Entry(window,textvariable=var1)
e1.grid(row=0,column=1)

var2 = StringVar()
e2 = Entry(window,textvariable=var2)
e2.grid(row=0,column=3)

var3 = StringVar()
e3 = Entry(window,textvariable=var3)
e3.grid(row=0,column=4)
'''
