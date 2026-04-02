from tkinter import *
main = Tk()
main.title("Okey for MT2")
v1=NONE
v2=[]
import webbrowser
def any_click(event):
    v3 =event.num
    btn = event.widget
    if v3 == 1 :
        btn.configure(bg='black')
        btn.configure(fg = "white")
    if v3 ==3:
        btn.configure(fg="black")
        if btn in bb:
            btn.configure(bg='blue')
        if btn in br:
            btn.configure(bg='red')
        if btn in by:
            btn.configure(bg='yellow')


def enable():
    for i in bb:
        i.configure(state='normal')
        i.configure(bg='blue')
        i.configure(fg='black')
    for i in br:
        i.configure(state='normal')
        i.configure(bg='red')
        i.configure(fg='black')
    for i in by:
        i.configure(state='normal')
        i.configure(bg='yellow')
        i.configure(fg='black')
bb=[]
br=[]
by=[]
b1=Button(main,text="1",font=20,bg="blue",height=2,width=4,)
b2=Button(main,text="2",font=20,bg="blue",height=2,width=4)
b3=Button(main,text="3",font=20,bg="blue",height=2,width=4)
b4=Button(main,text="4",font=20,bg="blue",height=2,width=4)
b5=Button(main,text="5",font=20,bg="blue",height=2,width=4)
b6=Button(main,text="6",font=20,bg="blue",height=2,width=4)
b7=Button(main,text="7",font=20,bg="blue",height=2,width=4)
b8=Button(main,text="8",font=20,bg="blue",height=2,width=4)
b1.grid(column=1,row=1)
b2.grid(column=1,row=2)
b3.grid(column=1,row=3)
b4.grid(column=1,row=4)
b5.grid(column=1,row=5)
b6.grid(column=1,row=6)
b7.grid(column=1,row=7)
b8.grid(column=1,row=8)

bb.append(b1)
bb.append(b2)
bb.append(b3)
bb.append(b4)
bb.append(b5)
bb.append(b6)
bb.append(b7)
bb.append(b8)
for button in bb:
    button.bind("<Button>", any_click)
r1=Button(main,text="1",font=20,bg="red",height=2,width=4)
r2=Button(main,text="2",font=20,bg="red",height=2,width=4)
r3=Button(main,text="3",font=20,bg="red",height=2,width=4)
r4=Button(main,text="4",font=20,bg="red",height=2,width=4)
r5=Button(main,text="5",font=20,bg="red",height=2,width=4)
r6=Button(main,text="6",font=20,bg="red",height=2,width=4)
r7=Button(main,text="7",font=20,bg="red",height=2,width=4)
r8=Button(main,text="8",font=20,bg="red",height=2,width=4)
r1.grid(column=2,row=1)
r2.grid(column=2,row=2)
r3.grid(column=2,row=3)
r4.grid(column=2,row=4)
r5.grid(column=2,row=5)
r6.grid(column=2,row=6)
r7.grid(column=2,row=7)
r8.grid(column=2,row=8)

br.append(r1)
br.append(r2)
br.append(r3)
br.append(r4)
br.append(r5)
br.append(r6)
br.append(r7)
br.append(r8)
for button in br:
    button.bind("<Button>", any_click)
y1=Button(main,text="1",font=20,bg="yellow",height=2,width=4)
y2=Button(main,text="2",font=20,bg="yellow",height=2,width=4)
y3=Button(main,text="3",font=20,bg="yellow",height=2,width=4)
y4=Button(main,text="4",font=20,bg="yellow",height=2,width=4)
y5=Button(main,text="5",font=20,bg="yellow",height=2,width=4)
y6=Button(main,text="6",font=20,bg="yellow",height=2,width=4)
y7=Button(main,text="7",font=20,bg="yellow",height=2,width=4)
y8=Button(main,text="8",font=20,bg="yellow",height=2,width=4)
y1.grid(column=3,row=1)
y2.grid(column=3,row=2)
y3.grid(column=3,row=3)
y4.grid(column=3,row=4)
y5.grid(column=3,row=5)
y6.grid(column=3,row=6)
y7.grid(column=3,row=7)
y8.grid(column=3,row=8)

by.append(y1)
by.append(y2)
by.append(y3)
by.append(y4)
by.append(y5)
by.append(y6)
by.append(y7)
by.append(y8)
def callback(url):
   webbrowser.open_new_tab(url)
for button in by:
    button.bind("<Button>", any_click)
en=Button(main,text="restart",font=20,bg="green",height=2,width=14,command=enable)
en.grid(column=1,row=9,columnspan=3)
#rs=Button(main,text="restore\nlast\nmove",font=('Helvetica 9'),bg="green",height=3,width=6,command=res)
#rs.grid(column=3,row=9, sticky='ensw')
la=Label(bg="#42e3f5",text="1+1+1 = 20\n2+2+2=30\n3+3+3=40\n4+4+4=50\n5+5+5=60\n6+6+6=70\n7+7+7=80\n8+8+8=90\n\n\nsame colors\n1+2+3 = 50\n2+3+4 = 60\n3+4+5 = 70\n4+5+6 = 80\n5+6+7 = 90\n6+7+8 = 100\n\ndef. colors\n1+2+3 = 10\n2+3+4 = 20\n3+4+5 = 30\n4+5+6 = 40\n5+6+7 = 50\n6+7+8 = 60")
la.grid(column=4,row=3,rowspan = 7, sticky='ewn')
la1=Label(text="لحساب ومتابعة\n\nلعبة الاوكي في\n\nماتين الرسمية\n\nOmer_Elkhooly",bg="#f5c542")
la1.bind("<Button-1>", lambda e:callback("https://t.me/OS_programming_bot"))
la1.grid(column=4,row=1,rowspan = 2, sticky='n')
main.resizable(FALSE,FALSE)
mainloop()

#pyinstaller -F -w okey.py