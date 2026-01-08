import tkinter as tk #model for gui
from time import strftime #current time and date



root=tk.Tk()
root.title ("Digital Clock") #title of output
def time():
    string =strftime("%H:%M:%S %p\n %D \n %A")#hours,minutes,seconds,date,days name 
    label.config(text=string)
    label.after(1000,time)
label=tk.Label(root,font=('calibri',30,'bold'),background='pink',foreground='black')
label.pack(anchor='center')
time()
root.mainloop()