from flask import Flask, render_template, request

app = Flask(__name__)

# Role-based skill recommendations
career_data = {
    "Data Analyst": {
        "extra_skills": ["Power BI", "Tableau", "R Programming", "Advanced Excel", "SQL"],
        "schedule": [
            "Week 1-2: Learn Advanced Excel",
            "Week 3-4: SQL Basics",
            "Week 5-6: Learn R Programming",
            "Week 7: Power BI",
            "Week 8: Tableau + Mini Project"
        ]
    },
    "Web Developer": {
        "extra_skills": ["HTML", "CSS", "JavaScript", "React", "Node.js"],
        "schedule": [
            "Week 1: HTML & CSS",
            "Week 2: JavaScript Basics",
            "Week 3-4: Advanced JavaScript",
            "Week 5: React",
            "Week 6: Backend with Node.js",
            "Week 7-8: Build Full Stack Project"
        ]
    },
    "Software Developer": {
        "extra_skills": ["Python", "Java", "DSA", "OOPS", "Git"],
        "schedule": [
            "Week 1-2: OOPS Concepts",
            "Week 3-4: Data Structures",
            "Week 5: Algorithms",
            "Week 6: Git & GitHub",
            "Week 7-8: Build Real-time Project"
        ]
    }
}

@app.route('/')
def register():
    return render_template('register.html')

@app.route('/details', methods=['POST'])
def details():
    return render_template('details.html')

@app.route('/result', methods=['POST'])
def result():
    role = request.form['role']
    current_skills = request.form['skills']

    if role in career_data:
        extra_skills = career_data[role]["extra_skills"]
        schedule = career_data[role]["schedule"]
    else:
        extra_skills = []
        schedule = []

    return render_template('result.html',
                           role=role,
                           current_skills=current_skills,
                           extra_skills=extra_skills,
                           schedule=schedule)
@app.route('/progress')
def progress():
    return render_template('progress.html')

if __name__ == '__main__':
    app.run(debug=True)