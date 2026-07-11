import tkinter as tk
from tkinter import messagebox, ttk
import psycopg2
import os
import webbrowser
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

cv_paths = {}

# =====================================
# Database Connection
# =====================================
def connect_to_postgre():
    """Connect to PostgreSQL database using environment variables."""
    #nb: change the connection parameters as per your local machine
    try:
        conn = psycopg2.connect(
            host=os.getenv("DB_HOST", "localhost"),
            database=os.getenv("DB_NAME", "cv_db"),
            user=os.getenv("DB_USER", "postgres"),
            password=os.getenv("DB_PASSWORD", "secure_recruit_pass")
        )
        return conn
    except Exception as e:
        messagebox.showerror("Connection Error", f"Failed to connect to database: {e}")
        return None

# =====================================
# Skills Management
# =====================================
def get_skills():
    """Get all skills from the listbox."""
    skills = skills_listbox.get(0, tk.END)
    return list(skills) if skills else []

def add_skill():
    """Add a skill to the listbox."""
    skill = skill_entry.get().strip()
    if not skill:
        messagebox.showwarning("Input Error", "Please enter a skill.")
        return
    if skills_listbox.size() >= 10:
        messagebox.showwarning("Limit", "Maximum 10 skills allowed.")
        return
    skills_listbox.insert(tk.END, skill)
    skill_entry.delete(0, tk.END)
    skill_entry.focus()

def remove_skill():
    """Remove selected skill from the listbox."""
    try:
        idx = skills_listbox.curselection()[0]
        skills_listbox.delete(idx)
    except IndexError:
        messagebox.showwarning("Selection Error", "Please select a skill to remove.")

# =====================================
# Skills Comparison
# =====================================
def compare_skills(skills, documents):
    """Compare candidate CVs with required skills."""
    occurrences_per_document = {}
    
    for i, doc in enumerate(documents):
        total_occurrences = 0
        cv_text_lower = doc['cv_text'].lower().split()
        
        for skill in skills:
            skill_words = skill.lower().split()
            for word in skill_words:
                total_occurrences += cv_text_lower.count(word)
        
        occurrences_per_document[f"doc{i}"] = (doc, total_occurrences)
    
    # Sort by occurrences (highest first)
    sorted_docs = sorted(
        occurrences_per_document.items(),
        key=lambda x: x[1][1],
        reverse=True
    )
    return [doc for _, (doc, _) in sorted_docs]

# =====================================
# CV Search
# =====================================
def search_cv():
    """Search CVs based on department, profile, and skills."""
    department_display = department_combobox.get().strip()
    department = department_display.split(" ")[0] if department_display else ""
    profile = profile_combobox.get().strip()
    
    if not department or not profile:
        messagebox.showwarning("Input Error", "Please select both Department and Profile.")
        return
    
    # Normalize profile name
    profile_map = {
        "Intern Observation": "intern observation",
        "Intern PFA": "intern PFA",
        "Intern PFE": "intern PFE",
        "Employee": "employee"
    }
    profile = profile_map.get(profile, profile.lower())
    
    conn = connect_to_postgre()
    if not conn:
        return
    
    try:
        cursor = conn.cursor()
        query = """
            SELECT name, mail, phone, cv_path, cv_text
            FROM condidat
            WHERE department = %s AND profil = %s
        """
        cursor.execute(query, (department, profile))
        rows = cursor.fetchall()
        
        if not rows:
            messagebox.showinfo("No Results", "No candidates found matching your criteria.")
            return
        
        documents = [
            {
                "name": row[0],
                "mail": row[1],
                "phone": row[2],
                "cv": row[3],
                "cv_text": row[4]
            }
            for row in rows
        ]
        
        # Clear the table
        for item in tree.get_children():
            tree.delete(item)
        
        # Sort by skills if any are specified
        skills = get_skills()
        if skills:
            documents = compare_skills(skills, documents)
        
        # Populate table
        cv_paths.clear()
        for index, doc in enumerate(documents):
            tree.insert("", "end", values=(doc['name'], doc['mail'], doc['phone']))
            cv_paths[index] = doc['cv']
        
        cursor.close()
        
    except Exception as e:
        messagebox.showerror("Query Error", f"Error searching CVs: {e}")
    finally:
        conn.close()

# =====================================
# PDF Management
# =====================================
def open_pdf(file_path):
    """Open a PDF file in the default browser."""
    if os.path.exists(file_path):
        webbrowser.open(file_path)
    else:
        messagebox.showerror("File Error", f"File not found: {file_path}")

def on_open_cv(event):
    """Handle double-click on CV row."""
    try:
        item = tree.selection()[0]
        index = tree.index(item)
        file_path = cv_paths.get(index)
        if file_path:
            open_pdf(file_path)
    except IndexError:
        messagebox.showwarning("Selection Error", "Please select a CV to open.")

# =====================================
# UI Setup
# =====================================
root = tk.Tk()
root.title("CV Search Interface")
root.geometry("1200x800")
root.config(bg="#f5f5f7")

# Configure styles
style = ttk.Style()
style.theme_use("clam")

# Colors
PRIMARY_COLOR = "#0071e3"
SECONDARY_COLOR = "#f5f5f7"
TEXT_COLOR = "#1d1d1f"
BORDER_COLOR = "#d2d2d7"

style.configure(
    "Treeview",
    background="#ffffff",
    foreground=TEXT_COLOR,
    fieldbackground="#ffffff",
    font=("Segoe UI", 10),
    rowheight=28
)
style.configure("Treeview.Heading", font=("Segoe UI", 11, "bold"), foreground=TEXT_COLOR)
style.map("Treeview", background=[("selected", PRIMARY_COLOR)], foreground=[("selected", "#ffffff")])

# Configure ttk.Combobox
style.configure("TCombobox", fieldbackground="#ffffff", foreground=TEXT_COLOR)

# =====================================
# Main Layout
# =====================================
# Header
header_frame = tk.Frame(root, bg=PRIMARY_COLOR, height=60)
header_frame.pack(fill=tk.X, padx=0, pady=0)
header_frame.pack_propagate(False)

header_label = tk.Label(
    header_frame,
    text="CV Search Interface",
    bg=PRIMARY_COLOR,
    fg="#ffffff",
    font=("Segoe UI", 24, "bold"),
    padx=20
)
header_label.pack(side=tk.LEFT, pady=10)

# Main content
content_frame = tk.Frame(root, bg="#f5f5f7")
content_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)

# Filters section
filters_frame = tk.LabelFrame(
    content_frame,
    text="Search Filters",
    bg="#ffffff",
    fg=TEXT_COLOR,
    font=("Segoe UI", 12, "bold"),
    padx=15,
    pady=15,
    relief=tk.FLAT,
    borderwidth=1
)
filters_frame.pack(fill=tk.X, pady=(0, 15))

# Department row
dept_frame = tk.Frame(filters_frame, bg="#ffffff")
dept_frame.pack(fill=tk.X, pady=8)
tk.Label(dept_frame, text="Department:", bg="#ffffff", fg=TEXT_COLOR, font=("Segoe UI", 10, "bold"), width=12, anchor="w").pack(side=tk.LEFT, padx=(0, 10))
department_combobox = ttk.Combobox(
    dept_frame,
    values=[
        "IT (Informatique)", 
        "PDR (Production & R&D)", 
        "LT (Logistique & Transport)", 
        "CM (Commerce & Marketing)", 
        "FC (Finance & Comptabilité)", 
        "HR (Ressources Humaines)", 
        "Other (Autre)"
    ],
    state="readonly",
    width=30,
    font=("Segoe UI", 10)
)
department_combobox.pack(side=tk.LEFT, fill=tk.X, expand=True)

# Profile row
prof_frame = tk.Frame(filters_frame, bg="#ffffff")
prof_frame.pack(fill=tk.X, pady=8)
tk.Label(prof_frame, text="Profile:", bg="#ffffff", fg=TEXT_COLOR, font=("Segoe UI", 10, "bold"), width=12, anchor="w").pack(side=tk.LEFT, padx=(0, 10))
profile_combobox = ttk.Combobox(
    prof_frame,
    values=["Intern Observation", "Intern PFA", "Intern PFE", "Employee"],
    state="readonly",
    width=30,
    font=("Segoe UI", 10)
)
profile_combobox.pack(side=tk.LEFT, fill=tk.X, expand=True)

# Skills section
skills_frame = tk.LabelFrame(
    content_frame,
    text="Required Skills (Optional)",
    bg="#ffffff",
    fg=TEXT_COLOR,
    font=("Segoe UI", 12, "bold"),
    padx=15,
    pady=15,
    relief=tk.FLAT,
    borderwidth=1
)
skills_frame.pack(fill=tk.X, pady=(0, 15))

# Skill input row
input_frame = tk.Frame(skills_frame, bg="#ffffff")
input_frame.pack(fill=tk.X, pady=(0, 10))
skill_entry = tk.Entry(input_frame, font=("Segoe UI", 10), bg="#f5f5f7", fg=TEXT_COLOR, relief=tk.FLAT, bd=1)
skill_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 10))
skill_entry.insert(0, "Enter a skill...")
skill_entry.bind("<FocusIn>", lambda e: skill_entry.delete(0, tk.END) if skill_entry.get() == "Enter a skill..." else None)

add_button = tk.Button(
    input_frame,
    text="Add Skill",
    command=add_skill,
    bg=PRIMARY_COLOR,
    fg="#ffffff",
    font=("Segoe UI", 10, "bold"),
    padx=15,
    pady=8,
    relief=tk.FLAT,
    cursor="hand2"
)
add_button.pack(side=tk.LEFT)

# Skills listbox
listbox_frame = tk.Frame(skills_frame, bg="#ffffff")
listbox_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 10))
skills_listbox = tk.Listbox(
    listbox_frame,
    font=("Segoe UI", 10),
    bg="#f5f5f7",
    fg=TEXT_COLOR,
    selectmode=tk.SINGLE,
    height=4,
    relief=tk.FLAT,
    bd=1
)
skills_listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

remove_button = tk.Button(
    skills_frame,
    text="Remove Selected Skill",
    command=remove_skill,
    bg="#ff3b30",
    fg="#ffffff",
    font=("Segoe UI", 10, "bold"),
    padx=15,
    pady=8,
    relief=tk.FLAT,
    cursor="hand2"
)
remove_button.pack(anchor="w")

# Search button
search_button = tk.Button(
    content_frame,
    text="Search CVs",
    command=search_cv,
    bg=PRIMARY_COLOR,
    fg="#ffffff",
    font=("Segoe UI", 12, "bold"),
    padx=30,
    pady=12,
    relief=tk.FLAT,
    cursor="hand2"
)
search_button.pack(anchor="w", pady=(0, 15))

# Results section
results_frame = tk.LabelFrame(
    content_frame,
    text="Search Results (Double-click to open CV)",
    bg="#ffffff",
    fg=TEXT_COLOR,
    font=("Segoe UI", 12, "bold"),
    padx=0,
    pady=0,
    relief=tk.FLAT,
    borderwidth=1
)
results_frame.pack(fill=tk.BOTH, expand=True)

# Treeview with scrollbar
tree_scroll = ttk.Scrollbar(results_frame)
tree_scroll.pack(side=tk.RIGHT, fill=tk.Y)

columns = ("Name", "Email", "Phone")
tree = ttk.Treeview(
    results_frame,
    columns=columns,
    show="headings",
    yscrollcommand=tree_scroll.set,
    height=15
)
tree_scroll.config(command=tree.yview)

tree.heading("Name", text="Name")
tree.heading("Email", text="Email")
tree.heading("Phone", text="Phone")

tree.column("Name", width=250)
tree.column("Email", width=300)
tree.column("Phone", width=150)

tree.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
tree.bind("<Double-1>", on_open_cv)

root.mainloop()
