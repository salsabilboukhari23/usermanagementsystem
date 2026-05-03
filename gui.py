import tkinter as tk
from tkinter import ttk, messagebox
import re
from models import create_user

class UserGUI:
    def __init__(self, root, collection):
        self.root = root
        self.collection = collection

        self.root.title("User Management System")
        self.root.geometry("900x500")

        self.build_ui()
        self.display_users()

    # ================= UI =================
    def build_ui(self):
        title = tk.Label(self.root, text="User Management System ", bg="#2c3e50", fg="white", font=("Arial", 16), pady=10)
        title.pack(fill="x")

        frame = tk.LabelFrame(self.root, text="User Information", padx=10, pady=10)
        frame.pack(fill="x", padx=10, pady=5)

        labels = ["First Name", "Last Name", "Birth Date", "Birth Place", "Mobile"]
        self.entries = []

        for i, label in enumerate(labels):
            tk.Label(frame, text=label).grid(row=0, column=i)
            entry = tk.Entry(frame)
            entry.grid(row=1, column=i, padx=5)
            self.entries.append(entry)

        self.entry_fn, self.entry_ln, self.entry_bd, self.entry_bp, self.entry_ph = self.entries

        # Buttons
        btn_frame = tk.Frame(frame)
        btn_frame.grid(row=2, column=0, columnspan=5, pady=10)

        tk.Button(btn_frame, text="+ Add User", bg="green", fg="white", command=self.add_user).grid(row=0, column=0, padx=5)
        tk.Button(btn_frame, text="Update", bg="blue", fg="white", command=self.update_user).grid(row=0, column=1, padx=5)
        tk.Button(btn_frame, text="Delete", bg="red", fg="white", command=self.delete_user).grid(row=0, column=2, padx=5)
        tk.Button(btn_frame, text="Clear", bg="gray", fg="white", command=self.clear_fields).grid(row=0, column=3, padx=5)

        # Search
        search_frame = tk.Frame(self.root)
        search_frame.pack(fill="x", padx=10)

        tk.Label(search_frame, text="Search User:").pack(side="left")
        self.search_entry = tk.Entry(search_frame)
        self.search_entry.pack(side="left", padx=5)

        tk.Button(search_frame, text="Search", command=self.search_user).pack(side="left")

        # Table
        columns = ("SL", "First Name", "Last Name", "Birth Date", "Birth Place", "Mobile")
        self.tree = ttk.Treeview(self.root, columns=columns, show="headings")

        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=120)

        self.tree.pack(fill="both", expand=True, padx=10, pady=10)
        self.tree.bind("<ButtonRelease-1>", self.select_user)

    # ================= FUNCTIONS =================

    def clear_fields(self):
        for entry in self.entries:
            entry.delete(0, tk.END)

    def validate(self):
        if any(not e.get() for e in self.entries):
            messagebox.showerror("Error", "Please fill in all fields")
            return False

        if not re.match(r"\d{4}-\d{2}-\d{2}", self.entry_bd.get()):
            messagebox.showerror("Error", "Date must be YYYY-MM-DD")
            return False

        return True

    def add_user(self):
        if not self.validate():
            return

        user = create_user(
            self.entry_fn.get(),
            self.entry_ln.get(),
            self.entry_bd.get(),
            self.entry_bp.get(),
            self.entry_ph.get()
        )

        try:
            self.collection.insert_one(user)
            messagebox.showinfo("Success", "User added")
            self.display_users()
            self.clear_fields()
        except:
            messagebox.showerror("Error", "Phone must be unique")

    def display_users(self):
        for row in self.tree.get_children():
            self.tree.delete(row)

        for i, user in enumerate(self.collection.find(), start=1):
            self.tree.insert("", "end", values=(
                i,
                user["first_name"],
                user["last_name"],
                user["birth_date"],
                user["birth_place"],
                user["phone"]
            ))

    def select_user(self, event):
        selected = self.tree.focus()
        values = self.tree.item(selected, "values")

        if values:
            for i, entry in enumerate(self.entries):
                entry.delete(0, tk.END)
                entry.insert(0, values[i+1])

    def update_user(self):
        selected = self.tree.focus()
        if not selected:
            return

        old_phone = self.tree.item(selected, "values")[5]

        new_data = create_user(
            self.entry_fn.get(),
            self.entry_ln.get(),
            self.entry_bd.get(),
            self.entry_bp.get(),
            self.entry_ph.get()
        )

        self.collection.update_one({"phone": old_phone}, {"$set": new_data})
        self.display_users()
        messagebox.showinfo("Success", "User updated")

    def delete_user(self):
        selected = self.tree.focus()
        if not selected:
            return

        phone = self.tree.item(selected, "values")[5]

        if messagebox.askyesno("Confirm", "Delete this user?"):
            self.collection.delete_one({"phone": phone})
            self.display_users()

    def search_user(self):
        keyword = self.search_entry.get()

        for row in self.tree.get_children():
            self.tree.delete(row)

        results = self.collection.find({
            "$or": [
                {"first_name": {"$regex": keyword, "$options": "i"}},
                {"last_name": {"$regex": keyword, "$options": "i"}},
                {"phone": {"$regex": keyword, "$options": "i"}}
            ]
        })

        for i, user in enumerate(results, start=1):
            self.tree.insert("", "end", values=(
                i,
                user["first_name"],
                user["last_name"],
                user["birth_date"],
                user["birth_place"],
                user["phone"]
            ))