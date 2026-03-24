from tkinter import*
from math import*
import tkinter as tk

mansLogs=Tk()
mansLogs.title('Kalkulators')
mansLogs.geometry('300x300')

e=Entry(mansLogs, width=15, bd=20, font=("Arial black",20))

btn0=Button(mansLogs, text='0', padx='40', pady='20', )
btn1=Button(mansLogs, text='1', padx='40', pady='20', )
btn2=Button(mansLogs, text='2', padx='40', pady='20', )
btn3=Button(mansLogs, text='3', padx='40', pady='20', )
btn4=Button(mansLogs, text='4', padx='40', pady='20', )
btn5=Button(mansLogs, text='5', padx='40', pady='20', )
btn6=Button(mansLogs, text='6', padx='40', pady='20', )
btn7=Button(mansLogs, text='7', padx='40', pady='20', )
btn8=Button(mansLogs, text='8', padx='40', pady='20', )
btn9=Button(mansLogs, text='9', padx='40', pady='20', )
btnSum=Button(mansLogs, text='+', padx='40', pady='20')
btnSub=Button(mansLogs, text='-', padx='40', pady='20')
btnReiz=Button(mansLogs, text='*', padx='40', pady='20')
btnZīm=Button(mansLogs, text='+/-', padx='40', pady='20')
btnEq=Button(mansLogs, text='=', padx='40', pady='20')
btnDel=Button(mansLogs, text='C', padx='40', pady='20')
btnKv=Button(mansLogs, text='x^2', padx='40', pady='20')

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

btnSum.grid(row=3, column=3)
btnSub.grid(row=2, column=3)
btnReiz.grid(row=1, column=3)
btnZīm.grid(row=5, column=0)
btnEq.grid(row=5, column=3)
btnDel.grid(row=1, column=0)
btnKv.grid(row=1, column=1)





mansLogs.mainloop()