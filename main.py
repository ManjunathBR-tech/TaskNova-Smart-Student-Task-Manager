import ttkbootstrap as tb
from tkinter import *
from tkinter import messagebox
from database import db, cursor

# =========================================
# MAIN WINDOW
# =========================================

app = tb.Window(themename="cyborg")

app.title("🌌 TaskNova - Smart Student Task Manager")

app.geometry("1500x850")

app.configure(bg="black")

content_frame = None


# =========================================
# CLEAR WINDOW
# =========================================

def clear_window():

    for widget in app.winfo_children():
        widget.destroy()


# =========================================
# CLEAR MAIN CONTENT
# =========================================

def clear_main_content():

    global content_frame

    for widget in content_frame.winfo_children():
        widget.destroy()


# =========================================
# DASHBOARD PAGE
# =========================================

def show_dashboard():

    clear_main_content()

    heading = Label(
        content_frame,
        text="🚀 Dashboard",
        font=("Segoe UI", 32, "bold"),
        fg="#bb86fc",
        bg="black"
    )

    heading.pack(pady=20)

    cards_frame = Frame(
        content_frame,
        bg="black"
    )

    cards_frame.pack(pady=20)

    # TOTAL TASKS

    total_card = Frame(
        cards_frame,
        bg="#1a1a1a",
        width=220,
        height=120
    )

    total_card.grid(row=0, column=0, padx=15)

    total_card.pack_propagate(False)

    Label(
        total_card,
        text="📚 Total Tasks",
        font=("Segoe UI", 16, "bold"),
        fg="white",
        bg="#1a1a1a"
    ).pack(pady=(20, 10))

    cursor.execute("SELECT COUNT(*) FROM tasks")

    total_tasks = cursor.fetchone()[0]

    Label(
        total_card,
        text=str(total_tasks),
        font=("Segoe UI", 28, "bold"),
        fg="#00bfff",
        bg="#1a1a1a"
    ).pack()

    # COMPLETED

    completed_card = Frame(
        cards_frame,
        bg="#1a1a1a",
        width=220,
        height=120
    )

    completed_card.grid(row=0, column=1, padx=15)

    completed_card.pack_propagate(False)

    Label(
        completed_card,
        text="✅ Completed",
        font=("Segoe UI", 16, "bold"),
        fg="white",
        bg="#1a1a1a"
    ).pack(pady=(20, 10))

    cursor.execute(
        "SELECT COUNT(*) FROM tasks WHERE status='Completed'"
    )

    completed_tasks = cursor.fetchone()[0]

    Label(
        completed_card,
        text=str(completed_tasks),
        font=("Segoe UI", 28, "bold"),
        fg="#00ff99",
        bg="#1a1a1a"
    ).pack()

    # PENDING

    pending_card = Frame(
        cards_frame,
        bg="#1a1a1a",
        width=220,
        height=120
    )

    pending_card.grid(row=0, column=2, padx=15)

    pending_card.pack_propagate(False)

    pending_tasks = total_tasks - completed_tasks

    Label(
        pending_card,
        text="⏰ Pending",
        font=("Segoe UI", 16, "bold"),
        fg="white",
        bg="#1a1a1a"
    ).pack(pady=(20, 10))

    Label(
        pending_card,
        text=str(pending_tasks),
        font=("Segoe UI", 28, "bold"),
        fg="#ff4d6d",
        bg="#1a1a1a"
    ).pack()

    # PRODUCTIVITY

    productivity_card = Frame(
        cards_frame,
        bg="#1a1a1a",
        width=220,
        height=120
    )

    productivity_card.grid(row=0, column=3, padx=15)

    productivity_card.pack_propagate(False)

    if total_tasks > 0:
        productivity = int(
            (completed_tasks / total_tasks) * 100
        )
    else:
        productivity = 0

    Label(
        productivity_card,
        text="🎯 Productivity",
        font=("Segoe UI", 16, "bold"),
        fg="white",
        bg="#1a1a1a"
    ).pack(pady=(20, 10))

    Label(
        productivity_card,
        text=f"{productivity}%",
        font=("Segoe UI", 28, "bold"),
        fg="#bb86fc",
        bg="#1a1a1a"
    ).pack()

    quote = Label(
        content_frame,
        text='"Success is the sum of small efforts repeated daily."',
        font=("Segoe UI", 16, "italic"),
        fg="#00ff99",
        bg="black"
    )

    quote.pack(pady=40)


# =========================================
# TASKS PAGE
# =========================================

def show_tasks():

    clear_main_content()

    heading = Label(
        content_frame,
        text="📝 Task Manager",
        font=("Segoe UI", 30, "bold"),
        fg="#bb86fc",
        bg="black"
    )

    heading.pack(pady=20)

    task_entry = tb.Entry(
        content_frame,
        width=50,
        font=("Segoe UI", 14)
    )

    task_entry.pack(pady=10)

    search_frame = Frame(
        content_frame,
        bg="black"
    )

    search_frame.pack(pady=10)

    search_entry = tb.Entry(
        search_frame,
        width=40,
        font=("Segoe UI", 12)
    )

    search_entry.grid(row=0, column=0, padx=10)

    task_list = Listbox(
        content_frame,
        width=90,
        height=20,
        bg="#1a1a1a",
        fg="white",
        font=("Segoe UI", 12),
        selectbackground="#bb86fc",
        selectforeground="black"
    )

    task_list.pack(pady=20)

    # LOAD TASKS

    def load_tasks():

        task_list.delete(0, END)

        query = "SELECT title, status FROM tasks"

        cursor.execute(query)

        tasks = cursor.fetchall()

        for task in tasks:

            task_text = f"{task[0]}  -  [{task[1]}]"

            task_list.insert(END, task_text)

    # ADD TASK

    def add_task():

        title = task_entry.get()

        if title == "":
            return

        query = """
        INSERT INTO tasks
        (user_id, title, subject, priority, deadline, status)

        VALUES (%s, %s, %s, %s, %s, %s)
        """

        values = (
            1,
            title,
            "General",
            "Medium",
            "2025-08-01",
            "Pending"
        )

        cursor.execute(query, values)

        db.commit()

        task_entry.delete(0, END)

        load_tasks()

    # DELETE TASK

    def delete_task():

        selected = task_list.curselection()

        if not selected:
            return

        task_text = task_list.get(selected[0])

        task_title = task_text.split("  - ")[0]

        query = "DELETE FROM tasks WHERE title=%s"

        cursor.execute(query, (task_title,))

        db.commit()

        load_tasks()

    # COMPLETE TASK

    def complete_task():

        selected = task_list.curselection()

        if not selected:
            return

        task_text = task_list.get(selected[0])

        task_title = task_text.split("  - ")[0]

        query = """
        UPDATE tasks
        SET status='Completed'
        WHERE title=%s
        """

        cursor.execute(query, (task_title,))

        db.commit()

        load_tasks()

    # SEARCH TASKS

    def search_tasks():

        search = search_entry.get()

        task_list.delete(0, END)

        query = """
        SELECT title, status
        FROM tasks
        WHERE title LIKE %s
        """

        value = (f"%{search}%",)

        cursor.execute(query, value)

        tasks = cursor.fetchall()

        for task in tasks:

            task_text = f"{task[0]}  -  [{task[1]}]"

            task_list.insert(END, task_text)

    # SEARCH BUTTON

    search_btn = tb.Button(
        search_frame,
        text="🔍 Search",
        bootstyle="info-outline",
        command=search_tasks
    )

    search_btn.grid(row=0, column=1, padx=10)

    # BUTTON FRAME

    button_frame = Frame(
        content_frame,
        bg="black"
    )

    button_frame.pack(pady=15)

    # BUTTONS

    add_btn = tb.Button(
        button_frame,
        text="➕ Add Task",
        bootstyle="success-outline",
        command=add_task
    )

    add_btn.grid(row=0, column=0, padx=10)

    delete_btn = tb.Button(
        button_frame,
        text="🗑 Delete Task",
        bootstyle="danger-outline",
        command=delete_task
    )

    delete_btn.grid(row=0, column=1, padx=10)

    complete_btn = tb.Button(
        button_frame,
        text="✅ Complete Task",
        bootstyle="info-outline",
        command=complete_task
    )

    complete_btn.grid(row=0, column=2, padx=10)

    load_tasks()


# =========================================
# ANALYTICS PAGE
# =========================================

def show_analytics():

    clear_main_content()

    heading = Label(
        content_frame,
        text="📊 Analytics",
        font=("Segoe UI", 30, "bold"),
        fg="#bb86fc",
        bg="black"
    )

    heading.pack(pady=30)

    analytics_text = """
📚 Productivity Analytics

✅ Track Completed Tasks
⏰ Monitor Pending Tasks
🎯 Improve Productivity
🔥 Build Study Streaks
"""

    analytics_label = Label(
        content_frame,
        text=analytics_text,
        font=("Consolas", 18),
        fg="white",
        bg="black",
        justify=LEFT
    )

    analytics_label.pack(pady=40)


# =========================================
# POMODORO PAGE
# =========================================

def show_pomodoro():

    clear_main_content()

    heading = Label(
        content_frame,
        text="⏳ Pomodoro Timer",
        font=("Segoe UI", 30, "bold"),
        fg="#bb86fc",
        bg="black"
    )

    heading.pack(pady=30)

    timer_label = Label(
        content_frame,
        text="25:00",
        font=("Segoe UI", 60, "bold"),
        fg="#00ff99",
        bg="black"
    )

    timer_label.pack(pady=40)


# =========================================
# CREATE MAIN UI
# =========================================

def create_main_ui():

    global content_frame

    clear_window()

    sidebar = Frame(
        app,
        bg="#111111",
        width=260
    )

    sidebar.pack(side=LEFT, fill=Y)

    sidebar.pack_propagate(False)

    logo = Label(
        sidebar,
        text="🌌 TaskNova",
        font=("Segoe UI", 24, "bold"),
        fg="#bb86fc",
        bg="#111111"
    )

    logo.pack(pady=30)

    menu = Label(
        sidebar,
        text="📚 MENU",
        font=("Segoe UI", 16, "bold"),
        fg="white",
        bg="#111111"
    )

    menu.pack(pady=20)

    dashboard_btn = tb.Button(
        sidebar,
        text="🏠 Dashboard",
        bootstyle="secondary-outline",
        width=22,
        command=show_dashboard
    )

    dashboard_btn.pack(pady=10)

    tasks_btn = tb.Button(
        sidebar,
        text="📝 Tasks",
        bootstyle="secondary-outline",
        width=22,
        command=show_tasks
    )

    tasks_btn.pack(pady=10)

    analytics_btn = tb.Button(
        sidebar,
        text="📊 Analytics",
        bootstyle="secondary-outline",
        width=22,
        command=show_analytics
    )

    analytics_btn.pack(pady=10)

    pomodoro_btn = tb.Button(
        sidebar,
        text="⏳ Pomodoro",
        bootstyle="secondary-outline",
        width=22,
        command=show_pomodoro
    )

    pomodoro_btn.pack(pady=10)

    logout_btn = tb.Button(
        sidebar,
        text="🚪 Logout",
        bootstyle="danger-outline",
        width=22,
        command=login_page
    )

    logout_btn.pack(pady=40)

    content_frame = Frame(
        app,
        bg="black"
    )

    content_frame.pack(
        side=LEFT,
        fill=BOTH,
        expand=True
    )

    show_dashboard()


# =========================================
# LOGIN PAGE
# =========================================

def login_page():

    clear_window()

    login_frame = Frame(
        app,
        bg="#111111",
        width=500,
        height=550
    )

    login_frame.place(
        relx=0.5,
        rely=0.5,
        anchor=CENTER
    )

    title = Label(
        login_frame,
        text="🌌 TaskNova Login",
        font=("Segoe UI", 28, "bold"),
        fg="#bb86fc",
        bg="#111111"
    )

    title.pack(pady=30)

    username_label = Label(
        login_frame,
        text="Username",
        font=("Segoe UI", 14),
        fg="white",
        bg="#111111"
    )

    username_label.pack(pady=10)

    username_entry = tb.Entry(
        login_frame,
        width=35,
        font=("Segoe UI", 12)
    )

    username_entry.pack(pady=10)

    password_label = Label(
        login_frame,
        text="Password",
        font=("Segoe UI", 14),
        fg="white",
        bg="#111111"
    )

    password_label.pack(pady=10)

    password_entry = tb.Entry(
        login_frame,
        width=35,
        show="*",
        font=("Segoe UI", 12)
    )

    password_entry.pack(pady=10)

    # LOGIN FUNCTION

    def login_user():

        username = username_entry.get()

        password = password_entry.get()

        query = """
        SELECT * FROM users
        WHERE username=%s AND password=%s
        """

        values = (username, password)

        cursor.execute(query, values)

        users = cursor.fetchall()

        if len(users) > 0:

            messagebox.showinfo(
                "Success",
                "🎉 Login Successful"
            )

            create_main_ui()

        else:

            messagebox.showerror(
                "Error",
                "❌ Invalid Username or Password"
            )

    # REGISTER FUNCTION

    def register_user():

        username = username_entry.get()

        password = password_entry.get()

        query = """
        INSERT INTO users(username, password)
        VALUES(%s, %s)
        """

        values = (username, password)

        try:

            cursor.execute(query, values)

            db.commit()

            messagebox.showinfo(
                "Success",
                "✅ Registration Successful"
            )

        except:

            messagebox.showerror(
                "Error",
                "Username may already exist"
            )

    # BUTTONS

    login_btn = tb.Button(
        login_frame,
        text="🔐 Login",
        bootstyle="success-outline",
        width=25,
        command=login_user
    )

    login_btn.pack(pady=20)

    register_btn = tb.Button(
        login_frame,
        text="📝 Register",
        bootstyle="info-outline",
        width=25,
        command=register_user
    )

    register_btn.pack(pady=10)


# =========================================
# START APP
# =========================================

login_page()

app.mainloop()