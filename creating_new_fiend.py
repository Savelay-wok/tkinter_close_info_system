from tkinter import *

main = Tk()
main.geometry('150x385')
main.title('creating_new_fiend')

def funktion_cow():
    lst = []
    array = []
    n = entry_name.get()
    db = entry_date_birth.get()
    v = entry_vactination.get()
    num = entry_number.get()
    w = entry_weight.get()
    c = entry_code.get()
    lst.append(n)
    lst.append(db)
    lst.append(v)
    lst.append(num)
    lst.append(w)
    lst.append(c)
    array.append(lst)

name_label = Label(main, text='name')
name_label.place(x=10, y=30)

entry_name = Entry(main)
entry_name.place(x=10, y=60)

date_birth_label = Label(main, text='date birth')
date_birth_label.place(x=10, y=90)

entry_date_birth = Entry(main)
entry_date_birth.place(x=10, y=120)

vactination_label = Label(main, text='vactination')
vactination_label.place(x=10, y=150)

entry_vactination = Entry(main)
entry_vactination.place(x=10, y=170)

number_label = Label(main, text='number')
number_label.place(x=10, y=200)

entry_number = Entry(main)
entry_number.place(x=10, y=220)

weight_label = Label(main, text='weight')
weight_label.place(x=10, y=250)

entry_weight = Entry(main)
entry_weight.place(x=10, y=280)

code_label = Label(main, text='code')
code_label.place(x=10, y=300)

entry_code = Entry(main)
entry_code.place(x=10, y=320)

get_button = Button(main, text='изменить', command=funktion_cow())
get_button.place(x=10, y=357)

main.mainloop()