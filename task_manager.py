from database import db, cursor


# ====================================
# ADD TASK FUNCTION
# ====================================

def add_task(user_id, title, subject, priority, deadline):

    query = """
    INSERT INTO tasks
    (user_id, title, subject, priority, deadline, status)

    VALUES (%s, %s, %s, %s, %s, %s)
    """

    values = (
        user_id,
        title,
        subject,
        priority,
        deadline,
        "Pending"
    )

    cursor.execute(query, values)

    db.commit()

    print("✅ Task Added Successfully")


# ====================================
# VIEW TASKS FUNCTION
# ====================================

def view_tasks():

    query = "SELECT * FROM tasks"

    cursor.execute(query)

    tasks = cursor.fetchall()

    for task in tasks:
        print(task)


# ====================================
# TEST ADD TASK
# ====================================

add_task(
    1,
    "Study Python",
    "Programming",
    "High",
    "2025-08-01"
)


# ====================================
# TEST VIEW TASKS
# ====================================

view_tasks()