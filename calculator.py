import tkinter as tk
root = tk.Tk()
root.title("Calculator")
root.geometry("330x380")

entry = tk.Entry(root,font=("Arial",20),justify="right")
entry.grid(row = 0, column = 0,pady=30,padx=10,columnspan=4,rowspan=1) 

def press(value):
    entry.insert(tk.END,value)

def clear():
    entry.delete(0,tk.END)
    
def calculator():
    try:
        result=eval(entry.get())
        entry.delete(0,tk.END)
        entry.insert(0,result)
    except:
        entry.delete(0,tk.END)
        entry.insert(0,"Error")
        
tk.Button(root,text="C",width=9,height=3).grid(row=1,column=0)
tk.Button(root,text="(",width=9,height=3).grid(row=1,column=1)
tk.Button(root,text=")",width=9,height=3).grid(row=1,column=2)
tk.Button(root,text="/",width=9,height=3).grid(row=1,column=3)

tk.Button(root,text="7",width=9,height=3).grid(row=2,column=0)
tk.Button(root,text="8",width=9,height=3).grid(row=2,column=1)
tk.Button(root,text="9",width=9,height=3).grid(row=2,column=2)
tk.Button(root,text="x",width=9,height=3).grid(row=2,column=3)

tk.Button(root,text="4",width=9,height=3).grid(row=3,column=0)
tk.Button(root,text="5",width=9,height=3).grid(row=3,column=1)
tk.Button(root,text="6",width=9,height=3).grid(row=3,column=2)
tk.Button(root,text="-",width=9,height=3).grid(row=3,column=3)

tk.Button(root,text="1",width=9,height=3).grid(row=4,column=0)
tk.Button(root,text="2",width=9,height=3).grid(row=4,column=1)
tk.Button(root,text="3",width=9,height=3).grid(row=4,column=2)
tk.Button(root,text="+",width=9,height=3).grid(row=4,column=3)

tk.Button(root,text="+/-",width=9,height=3).grid(row=5,column=0)
tk.Button(root,text="0",width=9,height=3).grid(row=5,column=1)
tk.Button(root,text=".",width=9,height=3).grid(row=5,column=2)
tk.Button(root,text="=",width=9,height=3).grid(row=5,column=3)

root.mainloop()

