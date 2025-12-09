import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3
from datetime import datetime

# Database setup
conn = sqlite3.connect('basil_paws.db')
cursor = conn.cursor()

cursor.execute('''
CREATE TABLE IF NOT EXISTS customers (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    phone TEXT,
    email TEXT
)
''')

cursor.execute('''
CREATE TABLE IF NOT EXISTS pets (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    customer_id INTEGER,
    name TEXT NOT NULL,
    species TEXT,
    breed TEXT,
    FOREIGN KEY(customer_id) REFERENCES customers(id)
)
''')

cursor.execute('''
CREATE TABLE IF NOT EXISTS appointments (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    customer_id INTEGER,
    pet_id INTEGER,
    service_type TEXT,
    date TEXT,
    time TEXT,
    FOREIGN KEY(customer_id) REFERENCES customers(id),
    FOREIGN KEY(pet_id) REFERENCES pets(id)
)
''')

conn.commit()


# =====================================================
# CLASS DEFINITIONS
# =====================================================
class Customer:
    def __init__(self, name, phone, email):
        self.name = name
        self.phone = phone
        self.email = email

    def save(self):
        cursor.execute(
            "INSERT INTO customers (name, phone, email) VALUES (?, ?, ?)",
            (self.name, self.phone, self.email)
        )
        conn.commit()


class Pet:
    def __init__(self, customer_id, name, species, breed):
        self.customer_id = customer_id
        self.name = name
        self.species = species
        self.breed = breed

    def save(self):
        cursor.execute(
            "INSERT INTO pets (customer_id, name, species, breed) VALUES (?, ?, ?, ?)",
            (self.customer_id, self.name, self.species, self.breed)
        )
        conn.commit()


class Appointment:
    def __init__(self, customer_id, pet_id, service_type, date, time):
        self.customer_id = customer_id
        self.pet_id = pet_id
        self.service_type = service_type
        self.date = date
        self.time = time

    def save(self):
        cursor.execute(
            "INSERT INTO appointments (customer_id, pet_id, service_type, date, time) VALUES (?, ?, ?, ?, ?)",
            (self.customer_id, self.pet_id, self.service_type, self.date, self.time)
        )
        conn.commit()


# =====================================================
# GUI BUILDER
# =====================================================

root = tk.Tk()
root.title("Basil & Paws Grooming Studio")
root.geometry("600x400")

notebook = ttk.Notebook(root)
notebook.pack(fill='both', expand=True)

# ---------------- CUSTOMER TAB ----------------
tab_customer = ttk.Frame(notebook)
notebook.add(tab_customer, text='Customers')

tk.Label(tab_customer, text="Customer Name").grid(row=0, column=0, pady=5)
entry_cust_name = tk.Entry(tab_customer)
entry_cust_name.grid(row=0, column=1)

tk.Label(tab_customer, text="Phone").grid(row=1, column=0, pady=5)
entry_cust_phone = tk.Entry(tab_customer)
entry_cust_phone.grid(row=1, column=1)

tk.Label(tab_customer, text="Email").grid(row=2, column=0, pady=5)
entry_cust_email = tk.Entry(tab_customer)
entry_cust_email.grid(row=2, column=1)

def add_customer():
    name, phone, email = entry_cust_name.get(), entry_cust_phone.get(), entry_cust_email.get()
    if not name:
        messagebox.showerror("Error", "Customer name is required.")
        return
    customer = Customer(name, phone, email)
    customer.save()
    messagebox.showinfo("Success", "Customer added successfully!")
    entry_cust_name.delete(0, tk.END)
    entry_cust_phone.delete(0, tk.END)
    entry_cust_email.delete(0, tk.END)
    refresh_customer_dropdown()

tk.Button(tab_customer, text="Add Customer", command=add_customer).grid(row=3, columnspan=2, pady=10)


# ---------------- PET TAB ----------------
tab_pet = ttk.Frame(notebook)
notebook.add(tab_pet, text='Pets')

def fetch_customers():
    cursor.execute("SELECT id, name FROM customers")
    return cursor.fetchall()

tk.Label(tab_pet, text="Select Owner").grid(row=0, column=0, pady=5)
selected_owner = tk.StringVar()
combo_pet_owner = ttk.Combobox(tab_pet, textvariable=selected_owner)
combo_pet_owner.grid(row=0, column=1, pady=5)

tk.Label(tab_pet, text="Pet Name").grid(row=1, column=0, pady=5)
entry_pet_name = tk.Entry(tab_pet)
entry_pet_name.grid(row=1, column=1)

tk.Label(tab_pet, text="Species").grid(row=2, column=0, pady=5)
entry_pet_species = tk.Entry(tab_pet)
entry_pet_species.grid(row=2, column=1)

tk.Label(tab_pet, text="Breed").grid(row=3, column=0, pady=5)
entry_pet_breed = tk.Entry(tab_pet)
entry_pet_breed.grid(row=3, column=1)

def add_pet():
    owner = combo_pet_owner.get()
    if not owner:
        messagebox.showerror("Error", "Please select a customer for this pet.")
        return

    owner_id = owner.split("-")[0]
    name, species, breed = entry_pet_name.get(), entry_pet_species.get(), entry_pet_breed.get()

    if not name:
        messagebox.showerror("Error", "Pet name is required.")
        return

    pet = Pet(owner_id, name, species, breed)
    pet.save()
    messagebox.showinfo("Success", f"{name} added successfully!")
    entry_pet_name.delete(0, tk.END)
    entry_pet_species.delete(0, tk.END)
    entry_pet_breed.delete(0, tk.END)
    refresh_pet_dropdown()

tk.Button(tab_pet, text="Add Pet", command=add_pet).grid(row=4, columnspan=2, pady=10)


# ---------------- APPOINTMENT TAB ----------------
tab_appt = ttk.Frame(notebook)
notebook.add(tab_appt, text='Appointments')

tk.Label(tab_appt, text="Select Customer").grid(row=0, column=0, pady=5)
selected_appt_customer = tk.StringVar()
combo_appt_customer = ttk.Combobox(tab_appt, textvariable=selected_appt_customer)
combo_appt_customer.grid(row=0, column=1)

tk.Label(tab_appt, text="Select Pet").grid(row=1, column=0, pady=5)
selected_appt_pet = tk.StringVar()
combo_appt_pet = ttk.Combobox(tab_appt, textvariable=selected_appt_pet)
combo_appt_pet.grid(row=1, column=1)

tk.Label(tab_appt, text="Service Type").grid(row=2, column=0, pady=5)
entry_service = tk.Entry(tab_appt)
entry_service.grid(row=2, column=1)

tk.Label(tab_appt, text="Date (YYYY-MM-DD)").grid(row=3, column=0, pady=5)
entry_date = tk.Entry(tab_appt)
entry_date.grid(row=3, column=1)

tk.Label(tab_appt, text="Time (HH:MM AM/PM)").grid(row=4, column=0, pady=5)
entry_time = tk.Entry(tab_appt)
entry_time.grid(row=4, column=1)

def add_appointment():
    cust = combo_appt_customer.get()
    pet = combo_appt_pet.get()
    if not cust or not pet:
        messagebox.showerror("Error", "Please select both customer and pet.")
        return

    cust_id = cust.split("-")[0]
    pet_id = pet.split("-")[0]
    service, date, time = entry_service.get(), entry_date.get(), entry_time.get()

    appointment = Appointment(cust_id, pet_id, service, date, time)
    appointment.save()
    messagebox.showinfo("Success", "Appointment scheduled successfully!")
    refresh_appt_list()

tk.Button(tab_appt, text="Add Appointment", command=add_appointment).grid(row=5, columnspan=2, pady=10)

# ---------------- VIEW TAB ----------------
tab_view = ttk.Frame(notebook)
notebook.add(tab_view, text="View Appointments")

tree = ttk.Treeview(tab_view, columns=("Customer", "Pet", "Service", "Date", "Time"), show="headings")
tree.heading("Customer", text="Customer")
tree.heading("Pet", text="Pet")
tree.heading("Service", text="Service")
tree.heading("Date", text="Date")
tree.heading("Time", text="Time")
tree.pack(fill='both', expand=True, pady=10)

# =====================================================
# REFRESH FUNCTIONS
# =====================================================
def refresh_customer_dropdown():
    customers = fetch_customers()
    values = [f"{c[0]}-{c[1]}" for c in customers]
    combo_pet_owner['values'] = values
    combo_appt_customer['values'] = values

def refresh_pet_dropdown():
    cursor.execute("SELECT id, name FROM pets")
    pets = cursor.fetchall()
    combo_appt_pet['values'] = [f"{p[0]}-{p[1]}" for p in pets]

def refresh_appt_list():
    for row in tree.get_children():
        tree.delete(row)
    cursor.execute("""
    SELECT customers.name, pets.name, appointments.service_type, appointments.date, appointments.time
    FROM appointments
    JOIN customers ON appointments.customer_id = customers.id
    JOIN pets ON appointments.pet_id = pets.id
    """)
    for record in cursor.fetchall():
        tree.insert("", tk.END, values=record)

refresh_customer_dropdown()
refresh_pet_dropdown()
refresh_appt_list()

root.mainloop()
conn.close()
