import tkinter as tk
from tkinter import messagebox

def calculate_total():

    prices = {
        'Pizza Slice': 12,
        'Burger': 20,
        'Pasta': 75,
        'Sandwitch': 7,
        'Juice': 50
    }
    total = 0
    for item,entry in entries.items():
        try:
            qty = int(entry.get())
            if qty > 0:
                total += prices[item] * qty
        except ValueError:
            messagebox.showerror("invalid input", "enter valid quantitieas")
            return
    
    total_label.config(text=f"Total < {total}")

def reset_feilds():
    for entry in entries.values():
        entry.delete(0,tk.END)
    total_label.config(text="Total: 0")

root = tk.Tk()
root.title("Restaurant Management System")
root.geometry("400x350")

tk.Label(root, text="item",font=("Arial",12,"bold")).grid(row=0,column=0,padx=10,pady=5)
tk.Label(root, text="price",font=("Arial",12,"bold")).grid(row=0,column=1,padx=10,pady=5)
tk.Label(root, text="Quantity",font=("Arial",12,"bold")).grid(row=0,column=2,padx=10,pady=5)
items = ["Pizza Slice","Burger","Pasta","Sandwitch","Juice"]
prices=[12,20,75,7,50]

entries={}

for i, (item,price) in enumerate(zip(items,prices),start=1):
    tk.Label(root,text="Total = 0", font=("Arial",12)).grid(row=i,column=1,padx=10, pady=5)
    tk.Label(root,text=f"Total = {price}", font=("Arial",12)).grid(row=i,column=1,padx=10, pady=5)
    entry = tk.Entry(root,width=5)
    entry.grid(row=i,column=2,padx=10,pady=5)
    entries[item] =entry

total_label = tk.Label(root,text="Total = 0",font=("Arial",14,"bold"),fg="green")
total_label.grid(row=len(items)+1,column=0,columnspan=3,pady=10)

calculate_btn = tk.Button(root,text="Calculate",command=calculate_total,bg="blue",fg="white")
calculate_btn.grid(row=len(items)+2,column=0,pady=10)

reset_btn = tk.Button(root,text="Reset",command=reset_feilds,bg="red",fg="white")
reset_btn.grid(row=len(items)+2,column=2,pady=10)

root.mainloop()