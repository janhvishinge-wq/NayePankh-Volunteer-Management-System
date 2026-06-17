
import customtkinter as ctk
import sqlite3
from tkinter import ttk, messagebox

ctk.set_appearance_mode("light")
ctk.set_default_color_theme("green")

# Database
conn = sqlite3.connect("nayepankh.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS volunteers(
id INTEGER PRIMARY KEY AUTOINCREMENT,
name TEXT,
skill TEXT,
phone TEXT
)
""")
conn.commit()

# Functions
def add_volunteer():
    name = name_entry.get()
    skill = skill_entry.get()
    phone = phone_entry.get()

    if not name or not skill:
        messagebox.showerror("Error", "Fill all fields")
        return

    cursor.execute(
        "INSERT INTO volunteers(name,skill,phone) VALUES(?,?,?)",
        (name, skill, phone)
    )

    conn.commit()
    load_data()

    name_entry.delete(0, "end")
    skill_entry.delete(0, "end")
    phone_entry.delete(0, "end")


def load_data():

    for row in tree.get_children():
        tree.delete(row)

    cursor.execute("SELECT * FROM volunteers")

    for row in cursor.fetchall():
        tree.insert("", "end", values=row)


def search_data():

    keyword = search_entry.get()

    for row in tree.get_children():
        tree.delete(row)

    cursor.execute(
        "SELECT * FROM volunteers WHERE name LIKE ?",
        ('%' + keyword + '%',)
    )

    for row in cursor.fetchall():
        tree.insert("", "end", values=row)


def generate_report():

    cursor.execute("SELECT COUNT(*) FROM volunteers")
    total = cursor.fetchone()[0]

    cursor.execute("""
    SELECT skill, COUNT(*)
    FROM volunteers
    GROUP BY skill
    """)

    data = cursor.fetchall()

    report = "📊 NayePankh Foundation Report\n\n"
    report += f"Total Volunteers: {total}\n\n"
    report += "Skills Distribution:\n\n"

    for skill, count in data:
        report += f"{skill}: {count}\n"

    messagebox.showinfo("NGO Report", report)


# Window
app = ctk.CTk()
app.title("NayePankh Foundation Dashboard")
app.geometry("1200x750")

# Header
title = ctk.CTkLabel(
    app,
    text="🌟 NayePankh Foundation Impact Dashboard",
    font=("Arial", 30, "bold")
)
title.pack(pady=20)

# Dashboard Card
card_frame = ctk.CTkFrame(app)
card_frame.pack(fill="x", padx=20)

card1 = ctk.CTkFrame(card_frame, width=220, height=120)
card1.pack(side="left", padx=20, pady=20)

ctk.CTkLabel(
    card1,
    text="👥 Volunteers",
    font=("Arial", 20, "bold")
).pack(pady=10)

cursor.execute("SELECT COUNT(*) FROM volunteers")
count = cursor.fetchone()[0]

ctk.CTkLabel(
    card1,
    text=str(count),
    font=("Arial", 32)
).pack()

# Form
form = ctk.CTkFrame(app)
form.pack(fill="x", padx=20)

name_entry = ctk.CTkEntry(
    form,
    placeholder_text="Volunteer Name",
    width=300,
    height=40
)
name_entry.grid(row=0, column=0, padx=10, pady=10)

skill_entry = ctk.CTkEntry(
    form,
    placeholder_text="Skill",
    width=300,
    height=40
)
skill_entry.grid(row=0, column=1, padx=10, pady=10)

phone_entry = ctk.CTkEntry(
    form,
    placeholder_text="Phone Number",
    width=300,
    height=40
)
phone_entry.grid(row=0, column=2, padx=10, pady=10)

ctk.CTkButton(
    form,
    text="Add Volunteer",
    command=add_volunteer,
    width=180,
    height=40
).grid(row=0, column=3, padx=10)

# Search + Report Buttons
search_frame = ctk.CTkFrame(app)
search_frame.pack(fill="x", padx=20, pady=10)

search_entry = ctk.CTkEntry(
    search_frame,
    placeholder_text="Search Volunteer",
    width=350,
    height=40
)
search_entry.pack(side="left", padx=10, pady=10)

ctk.CTkButton(
    search_frame,
    text="Search",
    command=search_data
).pack(side="left")

ctk.CTkButton(
    search_frame,
    text="📊 Generate NGO Report",
    command=generate_report
).pack(side="left", padx=10)

# Table Style
style = ttk.Style()
style.theme_use("clam")

style.configure(
    "Treeview",
    font=("Arial", 20),
    rowheight=50
)

style.configure(
    "Treeview.Heading",
    font=("Arial", 22, "bold")
)

# Table
table_frame = ctk.CTkFrame(app)
table_frame.pack(fill="both", expand=True, padx=20, pady=20)

columns = ("ID", "Name", "Skill", "Phone")

tree = ttk.Treeview(
    table_frame,
    columns=columns,
    show="headings"
)

tree.heading("ID", text="ID")
tree.heading("Name", text="Name")
tree.heading("Skill", text="Skill")
tree.heading("Phone", text="Phone")

tree.column("ID", width=100, anchor="center")
tree.column("Name", width=300, anchor="center")
tree.column("Skill", width=300, anchor="center")
tree.column("Phone", width=300, anchor="center")

tree.pack(fill="both", expand=True)

load_data()

app.mainloop()
