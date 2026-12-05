from flask import Flask, render_template, jsonify, request
import sqlite3

app = Flask(__name__)

def get_db_connection():
    conn = sqlite3.connect('zewail.db')
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/')
def index():
    return render_template('index.html')

# Endpoint 1: Summary KPIs & School-level Aggregation
@app.route('/api/schools_summary')
def schools_summary():
    conn = get_db_connection()
    rows = conn.execute('''
        SELECT 
            school,
            COUNT(id) as program_count,
            SUM(enrolled_students) as total_students,
            ROUND(AVG(avg_gpa), 2) as mean_gpa,
            ROUND(AVG(graduation_rate), 1) as mean_grad_rate,
            ROUND(AVG(scholarship_pct), 1) as mean_scholarship
        FROM programs
        GROUP BY school
    ''').fetchall()
    conn.close()
    return jsonify([dict(row) for row in rows])

# Endpoint 2: Programs filtered by School (or 'All')
@app.route('/api/programs')
def get_programs():
    school_filter = request.args.get('school', 'All')
    conn = get_db_connection()
    if school_filter == 'All':
        rows = conn.execute('SELECT * FROM programs ORDER BY enrolled_students DESC').fetchall()
    else:
        rows = conn.execute(
            'SELECT * FROM programs WHERE school = ? ORDER BY enrolled_students DESC',
            (school_filter,)
        ).fetchall()
    conn.close()
    return jsonify([dict(row) for row in rows])

# Endpoint 3: Multi-year Enrollment & Research Budget Trends
@app.route('/api/trends')
def get_trends():
    metric = request.args.get('metric', 'students')  # 'students' or 'research_budget_k'
    conn = get_db_connection()
    rows = conn.execute('SELECT year, school, students, research_budget_k FROM yearly_trends').fetchall()
    conn.close()

    # Pivot data by year for amCharts Multi-Line Series
    pivoted = {}
    for r in rows:
        yr = r['year']
        if yr not in pivoted:
            pivoted[yr] = {'year': yr}
        pivoted[yr][r['school']] = r[metric]

    return jsonify(list(pivoted.values()))

if __name__ == '__main__':
    app.run(debug=True, port=5000)