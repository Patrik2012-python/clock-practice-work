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

def date():
    date_format= strftime('%a / %d / %b / %Y')
    date_label.configure(text=date_format)
    date_label.after(1000,date)

def timezone():
    timezone_format= strftime('%Z')
    timezone_label.configure(text=timezone_format)
    timezone_label.after(1000,timezone)

    
    



heading= Label(window,text='Digital Clock',font=('Ariel',30))
heading.place(x=250,y=10)

clock_label= Label(window,font=('Ariel',80,'bold'))
clock_label.place(x=90,y=200)

date_label= Label(window,font=('Ariel',20,'bold'))
date_label.place(x=60,y=160)

timezone_label= Label(window,font=('Ariel',20,'bold'))
timezone_label.place(x=380,y=160)

time()
date()
timezone()



window.mainloop()
