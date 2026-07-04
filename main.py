from tkinter import Tk, Button, BOTH, END, Label, Scrollbar
from tkinter import ttk
from get_data import get_cow_data

main = Tk()
main.geometry('1000x1000')
main.title('Коровы')

data = get_cow_data()

columns = ('id', 'name', 'date_birth', 'vactination', 'number', 'weight', 'code')
tree = ttk.Treeview(columns=columns, show="headings")
tree.pack(fill=BOTH, expand=True)
tree.heading("id", text="id")
tree.heading("name", text="Имя")
tree.heading("date_birth", text="Дата рождения")
tree.heading("vactination", text="Прививки")
tree.heading("number", text="Номер загона")
tree.heading("weight", text="Вес")
tree.heading("code", text="Персональный код")

for row in data:
    tree.insert("", END, values=row)

main.mainloop()

print(data)
# id, имя (text), дата рождения (number), прививки (text), номер загона (number), вес (number), code (text)
