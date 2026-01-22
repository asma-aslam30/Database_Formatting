import sqlite3
import pandas as pd

def create_and_populate_db(db_name="agent_data.db"):
    # (Pehle wala code yahan aayega)
    conn = sqlite3.connect(db_name)
    cursor = conn.cursor()
    
    # Table drop aur create karna
    cursor.execute("DROP TABLE IF EXISTS student_records;")
    cursor.execute("""
        CREATE TABLE student_records (
            student_id INTEGER PRIMARY KEY,
            student_name TEXT,
            university_name TEXT,
            city TEXT
        );
    """)

    # Sample data
    data = [
        ("Ayesha Khan", "University of Karachi", "Karachi"),
        ("Bilal Ahmed", "UOK", "Karachi"),
        ("Zainab Ali", "karachi university", "Karachi"),
        ("Fahad Riaz", "KU", "Karachi"),
        ("Sara Nadeem", "Karachi Uni.", "Karachi"),
        ("Ali Murtaza", "NED University of Engineering & Technology", "Karachi"),
        ("Hina Malik", "NEDUET", "Karachi"),
        ("Usman Iqbal", "Lahore University of Management Sciences (LUMS)", "Lahore"),
        ("Nadia Saleem", "LUMS", "Lahore"),
    ]

    cursor.executemany("INSERT INTO student_records (student_name, university_name, city) VALUES (?, ?, ?);", data)
    conn.commit()

    print(f"Database '{db_name}' created and populated. Total records: {len(data)}")
    conn.close()

if __name__ == "__main__":
    create_and_populate_db()






    