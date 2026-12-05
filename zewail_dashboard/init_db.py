import sqlite3

def init_database():
    conn = sqlite3.connect('zewail.db')
    cursor = conn.cursor()

    # Drop existing tables if re-running
    cursor.execute('DROP TABLE IF EXISTS programs')
    cursor.execute('DROP TABLE IF EXISTS yearly_trends')

    # Table 1: Schools and Programs Data
    cursor.execute('''
        CREATE TABLE programs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            school TEXT NOT NULL,
            program_name TEXT NOT NULL,
            enrolled_students INTEGER NOT NULL,
            avg_gpa REAL NOT NULL,
            graduation_rate REAL NOT NULL,
            scholarship_pct REAL NOT NULL
        )
    ''')

    # Table 2: Enrollment & Research Budget Trends (2022 - 2026)
    cursor.execute('''
        CREATE TABLE yearly_trends (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            year TEXT NOT NULL,
            school TEXT NOT NULL,
            students INTEGER NOT NULL,
            research_budget_k INTEGER NOT NULL
        )
    ''')

    # Seed Data for Schools & Programs
    programs_data = [
        # School of Computational Sciences and AI (CSAI)
        ('CSAI', 'Data Science & AI (DSAI)', 420, 3.45, 94.0, 65.0),
        ('CSAI', 'Software Development', 380, 3.32, 91.5, 55.0),
        ('CSAI', 'IT & Cybersecurity', 310, 3.28, 89.0, 50.0),

        # School of Engineering (ENG)
        ('Engineering', 'Aerospace Engineering', 290, 3.38, 92.0, 70.0),
        ('Engineering', 'Nanotechnology & Nanoelectronics', 260, 3.51, 95.0, 80.0),
        ('Engineering', 'Renewable Energy Engineering', 240, 3.30, 90.5, 60.0),
        ('Engineering', 'Communications & Information', 330, 3.25, 88.5, 52.0),

        # School of Science (SCI)
        ('Science', 'Biomedical Sciences', 350, 3.62, 96.0, 78.0),
        ('Science', 'Nanoscience', 210, 3.55, 94.5, 82.0),
        ('Science', 'Physics of Earth & Universe', 160, 3.48, 93.0, 85.0),
        ('Science', 'Materials Science', 180, 3.40, 91.0, 75.0),

        # School of Business (BUS)
        ('Business', 'Finance & Actuarial Science', 270, 3.22, 92.5, 40.0),
        ('Business', 'Operations & Supply Chain', 230, 3.18, 90.0, 35.0),
        ('Business', 'Entrepreneurship & Innovation', 200, 3.29, 93.5, 45.0)
    ]

    cursor.executemany('''
        INSERT INTO programs (school, program_name, enrolled_students, avg_gpa, graduation_rate, scholarship_pct)
        VALUES (?, ?, ?, ?, ?, ?)
    ''', programs_data)

    # Seed Data for Yearly Trends
    trends_data = [
        ('2022', 'CSAI', 650, 450), ('2022', 'Engineering', 920, 780), ('2022', 'Science', 780, 820), ('2022', 'Business', 410, 210),
        ('2023', 'CSAI', 790, 560), ('2023', 'Engineering', 980, 830), ('2023', 'Science', 810, 860), ('2023', 'Business', 490, 260),
        ('2024', 'CSAI', 920, 690), ('2024', 'Engineering', 1030, 890), ('2024', 'Science', 840, 910), ('2024', 'Business', 570, 310),
        ('2025', 'CSAI', 1020, 810), ('2025', 'Engineering', 1080, 940), ('2025', 'Science', 875, 950), ('2025', 'Business', 640, 350),
        ('2026', 'CSAI', 1110, 950), ('2026', 'Engineering', 1120, 1020), ('2026', 'Science', 900, 990), ('2026', 'Business', 700, 400)
    ]

    cursor.executemany('''
        INSERT INTO yearly_trends (year, school, students, research_budget_k)
        VALUES (?, ?, ?, ?)
    ''', trends_data)

    conn.commit()
    conn.close()
    print("Database 'zewail.db' initialized successfully!")

if __name__ == '__main__':
    init_database()