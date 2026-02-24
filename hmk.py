from tkinter import *

root = Tk()
root.title("Music Player")
root.config(bg="white")

songs = ["Song A", "Song B", "Song C", "Song D", "Song E"]

listbox = Listbox(root, fg="black", bg="white")
listbox.pack()

for i in songs:
    listbox.insert(END, i)

def play_song():
    item = listbox.curselection()
    song = listbox.get(item)
    now_playing.config(text="Now Playing: " + song)

now_playing = Label(root, text="Now Playing: ...", fg="white", bg="black")
now_playing.pack()

play_button = Button(root, text="Play", fg="black", bg="white",command=play_song)
play_button.pack()






root.mainloop()