from flask import Flask, render_template, request, redirect, url_for
import sqlite3


# ---------------- FLASK APP ----------------
app = Flask(__name__)

# ---------------- HOME ----------------
@app.route('/')
def home():
    return render_template('index.html')

# ---------------- REGISTER ----------------
@app.route('/register', methods=['GET', 'POST'])
def register():

    if request.method == 'POST':
        fullname = request.form['fullname']
        email = request.form['email']
        password = request.form['password']

        conn = sqlite3.connect("interview.db")
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM users WHERE email=?", (email,))
        existing_user = cursor.fetchone()

        if existing_user:
            conn.close()
            return "Email already registered. Please Login."

        cursor.execute("""
            INSERT INTO users(fullname, email, password)
            VALUES (?, ?, ?)
        """, (fullname, email, password))

        conn.commit()
        conn.close()

        return redirect(url_for('login'))

    return render_template("register.html")

# ---------------- LOGIN ----------------
@app.route('/login', methods=['GET', 'POST'])
def login():

    if request.method == 'POST':

        email = request.form['email'].strip()
        password = request.form['password'].strip()

        conn = sqlite3.connect("interview.db")
        cursor = conn.cursor()

        cursor.execute(
            "SELECT * FROM users WHERE email=? AND password=?",
            (email, password)
        )

        user = cursor.fetchone()
        conn.close()

        if user:
            return redirect(url_for('dashboard'))
        else:
            return "Invalid Email or Password"

    return render_template("login.html")

# ---------------- DASHBOARD ----------------
@app.route('/dashboard')
def dashboard():
    return render_template("dashboard.html")

# ---------------- INTERVIEW ----------------
@app.route('/interview')
def interview():
    return render_template("interview.html")

# ---------------- RESULT ----------------
@app.route('/result', methods=['POST'])
def result():

    answer = request.form['answer']

    question = "Tell me about yourself."

    feedback = "Good attempt! Your response has been recorded successfully."

    score = 8

    email = "harsha123@gmail.com"

    conn = sqlite3.connect("interview.db")
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO results(email, question, answer, feedback, score)
        VALUES (?, ?, ?, ?, ?)
    """, (email, question, answer, feedback, score))

    conn.commit()
    conn.close()

    return render_template(
        "result.html",
        answer=answer,
        feedback=feedback,
        score=score
    )

# ---------------- MAIN ----------------
if __name__ == "__main__":
    app.run(debug=True)