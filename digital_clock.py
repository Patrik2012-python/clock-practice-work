from tkinter import *
from time import strftime
from tkinter.ttk import *



#this will create output window
window = Tk()

#a title for the window
window.title('digital clock')
#window size
window.geometry('700x400')
#bg color
window.configure(bg='orange')

def time():
    time_format= strftime('%H :%M :%S ')
    clock_label.configure(text=time_format)
    clock_label.after(1000,time)
    



heading= Label(window,text='Digital Clock',font=('Ariel',30))
heading.place(x=250,y=10)

clock_label= Label(window,font=('Ariel',60,'bold'))
clock_label.place(x=150,y=200)

time()



window.mainloop()
