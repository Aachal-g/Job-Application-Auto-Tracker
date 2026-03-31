import sqlite3

class DatabaseManager:
    def __init__(self):
        self.conn = sqlite3.connect("job_tracker.db")
        self.cursor = self.conn.cursor()
        self.create_table()

    def create_table(self):
        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS applications (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            company TEXT NOT NULL,
            role TEXT NOT NULL,
            platform TEXT NOT NULL,
            applied_date TEXT NOT NULL,
            status TEXT NOT NULL,
            follow_up_date TEXT NOT NULL
        )
        """)
        self.conn.commit()
        
    def insert_application(self, job):
        self.cursor.execute("""
        INSERT INTO applications 
        (company, role, platform, applied_date, status, follow_up_date)
        VALUES (?, ?, ?, ?, ?, ?)
        """, (
            job.company,
            job.role,
            job.platform,
            job.applied_date,
            job.status,
            job.follow_up_date
        ))
        self.conn.commit()
        
    def fetch_all_applications(self):
        self.cursor.execute("SELECT * FROM applications")
        return self.cursor.fetchall()
    
    def update_status(self, app_id, new_status):
        self.cursor.execute("""
        UPDATE applications
        SET status = ?
        WHERE id = ?
        """, (new_status, app_id))
        self.conn.commit()
        
    def delete_application(self, app_id):
        self.cursor.execute(
        "DELETE FROM applications WHERE id = ?",
        (app_id,)
    )
        self.conn.commit()

    def close_connection(self):
        self.conn.close()
        
    