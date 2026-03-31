from tkinter import*
from math import*
import tkinter as tk

#Izveidojam logu un noformējums
mansLogs=Tk()
mansLogs.title('Kalkulators')
mansLogs.geometry('480x460')
bg_color = "#000000"
btn_bg = "#333333"
op_bg = "#ff8800"
text_fg = "#FFFFFF"
mansLogs.configure(bg=bg_color)


#definē un parāda kas jāizdara pogai
def btn_click(number):
    current=e.get()
    e.delete(0, END)
    newNumber=str(current) + str(number)
    e.insert(0, newNumber)
    return 0
#definē ievades lauku
e=Entry(mansLogs, width=20, bd=10, font=("Helvetica",18), bg='#ffffff', fg='#000000', justify='right', relief='ridge')
#definē mainīgos
def btnComand(command):
    global number
    global mathOp
    global num1
    global num3
    mathOp=command
    num1=(float(e.get()))
    e.delete(0, END)
    return 0
#definē un parāda kas jāizdara pogām *, /, +, -
def vienads():
    global num2
    num2=(float(e.get()))
    result=0
    if mathOp=='+':
        result=num1+num2
    elif mathOp=='-':
        result=num1-num2
    elif mathOp=='*':
        result=num1*num2
    elif mathOp=='/':
        result=num1/num2
    else:
        result=0
    e.delete(0, END)
    e.insert(0, str(result))
    return 0
#definē un parāda kas jāizdara pogai clear
def Clear():
    e.delete(0, END)
    num1=0
    mathOp=''
    return 0
#definē un parāda kas jāizdara pogai sqrt
def sq_rt():
    global operator
    global num1
    global mathOp
    num1=(float(e.get()))
    num1=sqrt(num1)
    e.delete(0, END)
    e.insert(0, num1)
    return 0
#definē un parāda kas jāizdara pogai kvadrats
def kvadrats():
    global operator
    global num1
    global mathOp
    num1=(float(e.get()))
    num1=num1**2
    e.delete(0, END)
    e.insert(0, num1)
    return 0
#definē un parāda kas jāizdara pogai zīmju maiņa
def zīm():
    global operator
    global num1
    global mathOp
    num1=(float(e.get()))
    num1=num1*(-1)
    e.delete(0, END)
    e.insert(0, num1)
    return 0
#definē un parāda kas jāizdara pogai logaritms
def logaritms():
    global operator
    global num1
    global mathOp
    num1=(float(e.get()))
    num1=log(num1)
    e.delete(0, END)
    e.insert(0, str(num1))
    return 0
    
#lai definētu buttons un noformējums
btn0=Button(mansLogs, text='0', padx='40', pady='20', bd=6, command=lambda:btn_click(0), bg=btn_bg, fg=text_fg, font=("Helvetica",12)) 
btn1=Button(mansLogs, text='1', padx='40', pady='20', bd=6, command=lambda:btn_click(1), bg=btn_bg, fg=text_fg, font=("Helvetica",12))
btn2=Button(mansLogs, text='2', padx='40', pady='20', bd=6,command=lambda:btn_click(2), bg=btn_bg, fg=text_fg, font=("Helvetica",12))
btn3=Button(mansLogs, text='3', padx='40', pady='20', bd=6,command=lambda:btn_click(3), bg=btn_bg, fg=text_fg, font=("Helvetica",12))
btn4=Button(mansLogs, text='4', padx='40', pady='20', bd=6,command=lambda:btn_click(4), bg=btn_bg, fg=text_fg, font=("Helvetica",12))
btn5=Button(mansLogs, text='5', padx='40', pady='20', bd=6,command=lambda:btn_click(5), bg=btn_bg, fg=text_fg, font=("Helvetica",12))
btn6=Button(mansLogs, text='6', padx='40', pady='20', bd=6,command=lambda:btn_click(6), bg=btn_bg, fg=text_fg, font=("Helvetica",12))
btn7=Button(mansLogs, text='7', padx='40', pady='20', bd=6,command=lambda:btn_click(7), bg=btn_bg, fg=text_fg, font=("Helvetica",12))
btn8=Button(mansLogs, text='8', padx='40', pady='20', bd=6,command=lambda:btn_click(8), bg=btn_bg, fg=text_fg, font=("Helvetica",12))
btn9=Button(mansLogs, text='9', padx='40', pady='20', bd=6,command=lambda:btn_click(9), bg=btn_bg, fg=text_fg, font=("Helvetica",12))

btnSum=Button(mansLogs, text='+', padx='40', pady='20' , bd=6,command=lambda:btnComand('+'), bg=op_bg, fg='white', font=("Helvetica",12))
btnSub=Button(mansLogs, text='-', padx='40', pady='20' , bd=6,command=lambda:btnComand('-'), bg=op_bg, fg='white', font=("Helvetica",12))
btnReiz=Button(mansLogs, text='*', padx='40', pady='20' , bd=6,command=lambda:btnComand('*'), bg=op_bg, fg='white', font=("Helvetica",12))
btnZīm=Button(mansLogs, text='+/-', padx='40', pady='20', bd=6,command=zīm, bg=btn_bg, fg=text_fg, font=("Helvetica",12))
btnEq=Button(mansLogs, text='=', padx='40', pady='20' , bd=6,command=vienads, bg=op_bg, fg='white', font=("Helvetica",12))
btnDel=Button(mansLogs, text='C', padx='40', pady='20', bd=6,command=Clear, bg=btn_bg, fg=text_fg, font=("Helvetica",12))
btnKv=Button(mansLogs, text='x^2', padx='40', pady='20', bd=6,command=kvadrats, bg=btn_bg, fg=text_fg, font=("Helvetica",12))
btnKs=Button(mansLogs, text='√', padx='40', pady='20', bd=6,command=sq_rt, bg=btn_bg, fg=text_fg, font=("Helvetica",12))
btnDal=Button(mansLogs, text='/', padx='40', pady='20' , bd=6,command=lambda:btnComand('/'), bg=op_bg, fg='white', font=("Helvetica",12))
btnLog=Button(mansLogs, text='Log', padx='40', pady='20', bd=6,command=logaritms, bg=btn_bg, fg=text_fg, font=("Helvetica",12))
#parāda koordinātes uz loga
btn0.grid(row=5, column=1)
btn1.grid(row=4, column=0)
btn2.grid(row=4, column=1)
btn3.grid(row=4, column=2)
btn4.grid(row=3, column=0)
btn5.grid(row=3, column=1)
btn6.grid(row=3, column=2)
btn7.grid(row=2, column=0)
btn8.grid(row=2, column=1)
btn9.grid(row=2, column=2)

btnSum.grid(row=4, column=3)
btnSub.grid(row=3, column=3)
btnReiz.grid(row=2, column=3)
btnZīm.grid(row=5, column=0)
btnEq.grid(row=5, column=3)
btnDel.grid(row=1, column=0)
btnKv.grid(row=1, column=1)
btnKs.grid(row=1, column=2)
btnDal.grid(row=1, column=3)
btnLog.grid(row=5, column=2)


#izvietojums ievades laukam
e.grid(row=0, column=0, columnspan=4)



mansLogs.mainloop()