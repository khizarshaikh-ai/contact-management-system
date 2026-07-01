import tkinter as tk
from tkinter import messagebox, ttk
from src.manager import ContactManager


class ContactSystemGUI:
    def __init__(self, master_window):
        self.root = master_window
        self.root.title("Contact Management System")
        self.root.geometry("850x550")
        self.root.configure(bg="#1e1e2e")  # Sleek dark mode background

        self.manager = ContactManager()
        self.selected_index = None

        # Pre-declaring instance variables inside __init__ to satisfy PyCharm's linter
        self.name_entry = None
        self.phone_entry = None
        self.email_entry = None
        self.add_btn = None
        self.update_btn = None
        self.delete_btn = None
        self.clear_btn = None
        self.table = None

        # Customizing Tkinter Treeview Styling globally
        self.style = ttk.Style()
        self.style.theme_use("clam")
        self.style.configure("Treeview",
                             background="#252538",
                             foreground="#ffffff",
                             fieldbackground="#252538",
                             rowheight=30,
                             font=("Segoe UI", 10))
        self.style.map("Treeview", background=[("selected", "#007acc")])
        self.style.configure("Treeview.Heading",
                             background="#2d2d44",
                             foreground="#ffffff",
                             font=("Segoe UI", 10, "bold"))

        self.create_widgets()
        self.refresh_table()

    def create_widgets(self):
        # ----------------- LEFT PANEL: INPUT FORM -----------------
        form_frame = tk.Frame(self.root, bg="#1e1e2e", padx=20, pady=20)
        form_frame.pack(side="left", fill="y", padx=10)

        title_lbl = tk.Label(form_frame, text="CONTACT INFO", font=("Segoe UI", 14, "bold"), fg="#007acc", bg="#1e1e2e")
        title_lbl.pack(anchor="w", pady=(0, 20))

        # Inputs Setup (Explicit string geometry configurations used here to resolve type warnings)
        tk.Label(form_frame, text="Full Name", font=("Segoe UI", 10), fg="#a0a0b0", bg="#1e1e2e").pack(anchor="w",
                                                                                                       pady=2)
        self.name_entry = tk.Entry(form_frame, font=("Segoe UI", 11), bg="#2d2d44", fg="#ffffff",
                                   insertbackground="white", bd=0, highlightthickness=1, highlightbackground="#444466")
        self.name_entry.pack(fill="x", ipady=6, pady=(0, 15))

        tk.Label(form_frame, text="Phone Number", font=("Segoe UI", 10), fg="#a0a0b0", bg="#1e1e2e").pack(anchor="w",
                                                                                                          pady=2)
        self.phone_entry = tk.Entry(form_frame, font=("Segoe UI", 11), bg="#2d2d44", fg="#ffffff",
                                    insertbackground="white", bd=0, highlightthickness=1, highlightbackground="#444466")
        self.phone_entry.pack(fill="x", ipady=6, pady=(0, 15))

        tk.Label(form_frame, text="Email Address", font=("Segoe UI", 10), fg="#a0a0b0", bg="#1e1e2e").pack(anchor="w",
                                                                                                           pady=2)
        self.email_entry = tk.Entry(form_frame, font=("Segoe UI", 11), bg="#2d2d44", fg="#ffffff",
                                    insertbackground="white", bd=0, highlightthickness=1, highlightbackground="#444466")
        self.email_entry.pack(fill="x", ipady=6, pady=(0, 25))

        # Buttons Grid Setup
        btn_config = {"font": ("Segoe UI", 10, "bold"), "bd": 0, "cursor": "hand2", "fg": "#ffffff",
                      "activebackground": "#333333"}

        self.add_btn = tk.Button(form_frame, text="➕ Add Contact", bg="#2e7d32", command=self.handle_add, **btn_config)
        self.add_btn.pack(fill="x", ipady=8, pady=5)

        self.update_btn = tk.Button(form_frame, text="✏️ Update Selected", bg="#f57c00", command=self.handle_update,
                                    **btn_config)
        self.update_btn.pack(fill="x", ipady=8, pady=5)

        self.delete_btn = tk.Button(form_frame, text="🗑️ Delete Selected", bg="#c62828", command=self.handle_delete,
                                    **btn_config)
        self.delete_btn.pack(fill="x", ipady=8, pady=5)

        self.clear_btn = tk.Button(form_frame, text="🧹 Clear Fields", bg="#4e4e6a", command=self.clear_entries,
                                   **btn_config)
        self.clear_btn.pack(fill="x", ipady=6, pady=(20, 0))

        # ----------------- RIGHT PANEL: DATA VIEW -----------------
        view_frame = tk.Frame(self.root, bg="#252538", padx=10, pady=10)
        view_frame.pack(side="right", expand=True, fill="both", padx=15, pady=20)

        # Treeview Configuration
        columns = ("#", "Name", "Phone", "Email")
        self.table = ttk.Treeview(view_frame, columns=columns, show="headings", selectmode="browse")

        self.table.heading("#", text="#")
        self.table.heading("Name", text="Name")
        self.table.heading("Phone", text="Phone Number")
        self.table.heading("Email", text="Email Address")

        self.table.column("#", width=40, anchor="center")
        self.table.column("Name", width=180, anchor="w")
        self.table.column("Phone", width=140, anchor="w")
        self.table.column("Email", width=200, anchor="w")

        self.table.pack(expand=True, fill="both")
        self.table.bind("<<TreeviewSelect>>", self.handle_row_select)

    # ----------------- APP CORE LOGIC -----------------
    def refresh_table(self):
        """Reloads the listview canvas dynamically from backend state."""
        for item in self.table.get_children():
            self.table.delete(item)

        for idx, contact in enumerate(self.manager.get_all_contacts(), start=1):
            self.table.insert("", "end", values=(idx, contact.name, contact.phone, contact.email))

    def handle_row_select(self, event):
        """Populates fields automatically when a contact table row is selected."""
        selected = self.table.focus()
        if selected:
            values = self.table.item(selected, "values")
            self.selected_index = int(values[0]) - 1

            self.name_entry.delete(0, "end")
            self.name_entry.insert(0, values[1])

            self.phone_entry.delete(0, "end")
            self.phone_entry.insert(0, values[2])

            self.email_entry.delete(0, "end")
            self.email_entry.insert(0, values[3])

    def handle_add(self):
        name = self.name_entry.get()
        phone = self.phone_entry.get()
        email = self.email_entry.get()

        if not name or not phone or not email:
            messagebox.showwarning("Validation Error", "All input fields must be filled completely.")
            return

        self.manager.add_contact(name, phone, email)
        self.refresh_table()
        self.clear_entries()

    def handle_update(self):
        if self.selected_index is None or self.selected_index < 0:
            messagebox.showwarning("Selection Missing",
                                   "Please select an existing contact from the right-hand table first.")
            return

        name = self.name_entry.get()
        phone = self.phone_entry.get()
        email = self.email_entry.get()

        if self.manager.update_contact(self.selected_index, name, phone, email):
            messagebox.showinfo("Success", "Contact details updated flawlessly.")
            self.refresh_table()
            self.clear_entries()
        else:
            messagebox.showerror("Error", "Action failed. Index mismatched or missing.")

    def handle_delete(self):
        if self.selected_index is None or self.selected_index < 0:
            messagebox.showwarning("Selection Missing",
                                   "Please click on the contact you want to remove inside the table view.")
            return

        confirm = messagebox.askyesno("Confirmation",
                                      "Are you sure you want to permanently delete this contact profile?")
        if confirm:
            if self.manager.delete_contact(self.selected_index):
                self.refresh_table()
                self.clear_entries()

    def clear_entries(self):
        self.selected_index = None
        self.name_entry.delete(0, "end")
        self.phone_entry.delete(0, "end")
        self.email_entry.delete(0, "end")
        self.table.selection_remove(self.table.selection())


if __name__ == "__main__":
    # Renamed the global variable from 'root' to 'app_window' to resolve scope shadowing warning
    app_window = tk.Tk()
    app = ContactSystemGUI(app_window)
    app_window.mainloop()