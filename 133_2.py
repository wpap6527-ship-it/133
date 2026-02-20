from tkinter import *
window=Tk()


window.title("demo window")
window.geometry("400x500")



f=Frame(master=window,height=200,width=300,bg="white")

l1=Label(f,text="full name",bg="lightblue",fg="white",width=12)
l2=Label(f,text="email id",bg="lightblue",fg="white",width=12)

l3=Label(f,text="enter password",bg="lightblue",fg="white",width=12)


ne=Entry(f)
ee=Entry(f)
pe=Entry(f,show="*")


def display():
    na=ne.get()
    g="hey "+na
    m="\n congradulations for your new account"
    tb.insert(END,g)
    tb.insert(END,m)

tb=Text(bg="white",fg="black")
b=Button(text="create account",command=display,bg="red")
f.place(x=20,y=0)
l1.place(x=20,y=20)
ne.place(x=150,y=20)
l2.place(x=20,y=80)  
ee.place(x=150,y=80)
l3.place(x=20,y=140)
pe.place(x=150,y=140)
b.place(x=130,y=210)
tb.place(y=250)





window.mainloop()








