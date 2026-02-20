from tkinter import *
window=Tk()


window.title("demo window")
window.geometry("400x500")

n=[[7,8,9],[4,5,6],[1,2,3],["#",0,"*"]]

for i in range(4):
    window.columnconfigure(i,weight=1,minsize=75)
    window.rowconfigure(i,weight=1,minsize=50)

for i in range(4):
    for j in range(3):
        f=Frame(master=window,relief=SUNKEN,borderwidth=1,bg="white")
        f.grid(row=i,column=j,sticky="nsew")

        l1=Label(master=f,text=n[i][j],bg="white",font=("arial",18))
        l1.pack(padx=5,pady=5)











window.mainloop()
