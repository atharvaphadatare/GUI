import tkinter as tk, random

def check():
	g = int (e.get())
	l.config (text="LOW" if g < n else "HIGH" if g > n else "WIN")
	e.delete (0, 9)
r = tk.Tk()
n = random.randint (1, 99)
e = tk.Entry(r)
e.pack()
tk.Button (r, text="GO", command=check) .pack()
l = tk.Label(r)
l.pack()
r.mainloop()	