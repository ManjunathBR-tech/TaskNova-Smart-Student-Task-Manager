from database import db, cursor


# ====================================
# REGISTER FUNCTION
# ====================================

def register_user(username, password):

    query = """
    INSERT INTO users (username, password)
    VALUES (%s, %s)
    """

    values = (username, password)

    cursor.execute(query, values)

    db.commit()

    print("✅ User Registered Successfully")


# ====================================
# LOGIN FUNCTION
# ====================================

def login_user(username, password):

    query = """
    SELECT * FROM users
    WHERE username = %s AND password = %s
    """

    values = (username, password)

    cursor.execute(query, values)

    user = cursor.fetchone()

    if user:
        print("🎉 Login Successful")
    else:
        print("❌ Invalid Username or Password")


# ====================================
# TEST REGISTER
# ====================================

register_user(
    "manju",
    "1234"
)


# ====================================
# TEST LOGIN
# ====================================

login_user(
    "manju",
    "1234"
)