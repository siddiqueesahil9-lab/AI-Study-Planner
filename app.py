from flask import Flask, render_template, request, redirect
import sqlite3
import random

app = Flask(__name__)

quotes = [

    "Success is the sum of small efforts repeated daily.",

    "Push yourself because no one else will do it for you.",

    "Small progress is still progress.",

    "Discipline beats motivation.",

    "Focus on your goals, not distractions."

]

conn = sqlite3.connect(
    'studyplanner.db',
    check_same_thread=False
)

cursor = conn.cursor()

cursor.execute('''
CREATE TABLE IF NOT EXISTS plans (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    task TEXT
)
''')

conn.commit()

@app.route('/', methods=['GET', 'POST'])
def home():

    plans = []

    quote = random.choice(quotes)

    if request.method == 'POST':

        subjects = request.form['subjects']

        subject_list = subjects.split(',')

        parsed_subjects = []

        for item in subject_list:

            name, difficulty = item.split('-')

            parsed_subjects.append(
                (name.strip(), int(difficulty))
            )

        parsed_subjects.sort(
            key=lambda x: x[1],
            reverse=True
        )

        times = [
            "9 AM",
            "11 AM",
            "2 PM",
            "4 PM",
            "6 PM"
        ]

        for i in range(len(parsed_subjects)):

            if i < len(times):

                task = (
                    f"{times[i]} → "
                    f"Study {parsed_subjects[i][0]}"
                )

                plans.append(task)

                cursor.execute(
                    "INSERT INTO plans (task) VALUES (?)",
                    (task,)
                )

                conn.commit()

    cursor.execute(
        "SELECT id, task FROM plans"
    )

    saved_plans = cursor.fetchall()

    return render_template(
        'index.html',
        plans=plans,
        saved_plans=saved_plans,
        quote=quote
    )

@app.route('/delete/<int:id>')
def delete(id):

    cursor.execute(
        "DELETE FROM plans WHERE id=?",
        (id,)
    )

    conn.commit()

    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)