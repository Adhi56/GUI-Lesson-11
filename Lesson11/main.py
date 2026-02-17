from tkinter import *
from tkinter.filedialog import *

root = Tk()
root.geometry('700x400')
root.config(background='white')
root.title('Memorizer')

def add_item():
    listbox.insert(END, valueinput.get())
    valueinput.delete(0, END)

def delete_item():
    item = listbox.curselection()
    if item:
        listbox.delete(item)

def open_file():
    f = askopenfile(title='open file')
    listbox.delete(0,END)

    items = f.readlines()
    for item in items:
        listbox.insert(END, item.strip())
    
def save_file():
    f = asksaveasfile(defaultextension=".txt")
    if f:
        for item in listbox.get(0,END):
            print(item.strip(), file=f)
        listbox.delete(0,END)

savebutton = Button(root, text = 'SAVE', fg = 'black', bg = 'white', bd = 15, command = save_file)
savebutton.pack(padx = 5, pady =5)

addbutton = Button(root, text = 'ADD', fg= 'black', bg = 'white', bd = 15, command = add_item)
addbutton.pack(padx =5, pady = 5)

valueinput = Entry(root, bg = 'black', fg = 'white')
valueinput.pack(padx = 5, pady =5)

openbutton = Button(root, text  = 'OPEN', fg = 'black', bg = 'white', bd = 15, command = open_file)
openbutton.pack(side= LEFT, padx = 5, pady =5)

deletebutton = Button(root, text = 'DELETE', fg = 'black', bg = 'white', bd = 15, command = delete_item)
deletebutton.pack(side = RIGHT, padx = 5, pady =5)

frame = Frame(root, background='white')
frame.pack(side = 'right')

scrollbar = Scrollbar(frame, orient= 'vertical')
scrollbar.pack(fill = Y, side = 'right')

listbox = Listbox(frame, width= 70, yscrollcommand= scrollbar.set, background='red')

for i in range(1,101):
    listbox.insert(END, "LIST"+ str(i))

listbox.pack(side = LEFT, padx = 5)
scrollbar.config(command = listbox.yview)





root.mainloop()