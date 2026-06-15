from flask import Flask, render_template, redirect
import sqlite3

app = Flask(__name__)

def init_db():
    conn = sqlite3.connect('team.db')
    c = conn.cursor()

    c.execute('''
        CREATE TABLE IF NOT EXISTS members(
            id INTEGER PRIMARY KEY,
            name TEXT,
            available INTEGER
        )
    ''')

    c.execute("SELECT COUNT(*) FROM members")
    count = c.fetchone()[0]

    if count == 0:
        members = [
            ("Hemanth",1),
            ("Ravi",0),
            ("Priya",1)
        ]

        c.executemany(
            "INSERT INTO members(name,available) VALUES(?,?)",
            members
        )

    conn.commit()
    conn.close()

init_db()

@app.route('/')
def home():

    conn = sqlite3.connect('team.db')
    c = conn.cursor()

    c.execute("SELECT * FROM members")
    members = c.fetchall()

    conn.close()

    return render_template(
        'index.html',
        members=members
    )

@app.route('/toggle/<int:id>')
def toggle(id):

    conn = sqlite3.connect('team.db')
    c = conn.cursor()

    c.execute(
        "UPDATE members SET available = NOT available WHERE id=?",
        (id,)
    )

    conn.commit()
    conn.close()

    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)