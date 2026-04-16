import tkinter as tk
from tkinter import messagebox
from openpyxl import Workbook, load_workbook
import os
import smtplib
from email.message import EmailMessage

excel_file = "customer_purchases.xlsx"
if not os.path.exists(excel_file):
    wb = Workbook()
    ws = wb.active
    ws.title = "Purchases"
    ws.append(["Customer Name", "Phone", "Item", "Price", "Quantity", "Total"])
    wb.save(excel_file)

items = []
selected_index = None

def add_item():
    global selected_index
    try:
        item = item_entry.get()
        price = float(price_entry.get())
        qty = int(quantity_entry.get())
        total = price * qty

        if selected_index is not None:
            items[selected_index] = (item, price, qty, total)
            update_item_list()
            selected_index = None
        else:
            items.append((item, price, qty, total))
            item_list.insert(tk.END, f"{item} - {qty} x {price:.2f} = {total:.2f}")

        clear_item_fields()
        update_total()

    except ValueError:
        messagebox.showerror("Invalid Input", "Enter valid numbers for price and quantity.")

def update_item_list():
    item_list.delete(0, tk.END)
    for itm, prc, qty, ttl in items:
        item_list.insert(tk.END, f"{itm} - {qty} x {prc:.2f} = {ttl:.2f}")
    update_total()

def select_item(event):
    global selected_index
    try:
        index = item_list.curselection()[0]
        selected_index = index
        itm, prc, qty, _ = items[index]
        item_entry.delete(0, tk.END)
        item_entry.insert(0, itm)
        price_entry.delete(0, tk.END)
        price_entry.insert(0, str(prc))
        quantity_entry.delete(0, tk.END)
        quantity_entry.insert(0, str(qty))
    except IndexError:
        pass

def delete_item():
    global selected_index
    if selected_index is not None:
        items.pop(selected_index)
        update_item_list()
        clear_item_fields()
        selected_index = None

def clear_item_fields():
    item_entry.delete(0, tk.END)
    price_entry.delete(0, tk.END)
    quantity_entry.delete(0, tk.END)

def update_total():
    grand_total = sum(i[3] for i in items)
    total_label.config(text=f"Total: {grand_total:.2f}")

def save_data():
    name = name_entry.get()
    phone = phone_entry.get()
    if not name or not phone:
        messagebox.showerror("Missing Info", "Enter customer name and phone.")
        return
    if not items:
        messagebox.showerror("No Items", "Please add at least one item.")
        return
    
    email = email_entry.get()
    if not email:
        messagebox.showerror("Missing Email", "Please enter an email address")
        return

    wb = load_workbook(excel_file)
    ws = wb.active
    for itm, prc, qty, ttl in items:
        ws.append([name, phone, itm, prc, qty, ttl])
    wb.save(excel_file)

    save_receipt(name, phone)
    
    receipt_filename = f"{name}_receipt.txt"
    send_email_receipt(name, email, receipt_filename)

    messagebox.showinfo("Success", "Purchase saved and receipt generated.")
    reset_form()

def save_receipt(name, phone):
    with open(f"{name}_receipt.txt", "w") as f:
        f.write(f"Receipt for {name}\nPhone: {phone}\n")
        f.write("=" * 30 + "\n")
        total_sum = 0
        for itm, prc, qty, ttl in items:
            f.write(f"{itm}: {qty} x {prc:.2f} = {ttl:.2f}\n")
            total_sum += ttl
        f.write("=" * 30 + "\n")
        f.write(f"Total Amount: {total_sum:.2f}\n")
        f.write(f"Thank you for patronizing us")

def send_email_receipt(name, customer_email, receipt_path):
    try:
        sender_email = "nnejidaniel5@gmail.com"
        sender_password = "rgfvsevuxpzctnyw"
        subject = f"Receipt for {name}'s Purchase."
        
        msg = EmailMessage()
        msg["From"] = sender_email
        msg["To"] = customer_email
        msg["Subject"] = subject
        
        with open(receipt_path, "r") as file:
            receipt_text = file.read()
        msg.set_content(receipt_text)
        
        with smtplib.SMTP_SSL("SMTP.gmail.com", 465) as smtp:
            smtp.login(sender_email, sender_password)
            smtp.send_message(msg)
            
        print("Email sent successfully.")
        
    except Exception as e:
        print(f"Error sending email: {e}")
        
        
def reset_form():
    name_entry.delete(0, tk.END)
    phone_entry.delete(0, tk.END)
    clear_item_fields()
    item_list.delete(0, tk.END)
    total_label.config(text="Total: 0.00")
    items.clear()
    global selected_index
    selected_index = None

root = tk.Tk()
root.title("Customer Purchase System")
root.geometry("480x600")

tk.Label(root, text="Customer Name").pack()
name_entry = tk.Entry(root)
name_entry.pack()

tk.Label(root, text="Phone Number").pack()
phone_entry = tk.Entry(root)
phone_entry.pack()

tk.Label(root, text="Email Address").pack()
email_entry = tk.Entry(root)
email_entry.pack()

tk.Label(root, text="Item Name").pack()
item_entry = tk.Entry(root)
item_entry.pack()

tk.Label(root, text="Price").pack()
price_entry = tk.Entry(root)
price_entry.pack()

tk.Label(root, text="Quantity").pack()
quantity_entry = tk.Entry(root)
quantity_entry.pack()

tk.Button(root, text="Add / Update Item", command=add_item).pack(pady=5)

tk.Label(root, text="Items Added:").pack()
item_list = tk.Listbox(root, width=55, height=8)
item_list.pack()
item_list.bind('<<ListboxSelect>>', select_item)

tk.Button(root, text="Delete Selected Item", command=delete_item).pack(pady=5)

total_label = tk.Label(root, text="Total: 0.00", font=("Arial", 14))
total_label.pack(pady=5)

tk.Button(root, text="Save Purchase & Generate Receipt", command=save_data, bg="green", fg="white").pack(pady=10)

root.mainloop()
