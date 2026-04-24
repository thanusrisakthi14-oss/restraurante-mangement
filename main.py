import tkinter as tk
from tkinter import messagebox
menu_prices={
    "Burger":100,
    "French Fries":50,
    "Chicken Nuggets":80,
    "Pizza":150,
    "Biryani":230,
    "Fried Rice":130,
    "Ice Cream":50,
    "Coke":10
}
cart={}
def add_items(item):
    price=menu_prices[item]
    if item in cart:
        cart[item]+=price
    else:
        cart[item]=price
    status_label.config(text=f"{item} added !")
def calculate_total():
    total=sum(cart.values())
    messagebox.showinfo("Total Bill",f"Total Amount: ${total}")
window=tk.Tk()
window.title("Food Ordering App")
window.geometry("300x300")
for item in menu_prices:
    btn=tk.Button(window,text=f"{item} - ${menu_prices[item]}",command=lambda i=item:add_items(i),width=25)
    btn.pack(pady=5)
total_btn=tk.Button(window,text="Total",command=calculate_total,bg="green",fg="white",width=25)
total_btn.pack(pady=15)
status_label=tk.Label(window,text="")
status_label.pack()
window.mainloop()