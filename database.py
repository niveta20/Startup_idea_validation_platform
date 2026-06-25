import sqlite3
import pandas as pd

class Database:
    def __init__(self):
        self.conn = sqlite3.connect("reports.db")
        self.cursor = self.conn.cursor()
        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS reports(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT,
            startup_name TEXT,
            description TEXT,
            category TEXT,
            market_demand INTEGER,
            innovation INTEGER,
            competition INTEGER,
            scalability INTEGER,
            feasibility INTEGER,
            revenue_potential INTEGER,
            total_score INTEGER,
            percentage REAL,
            status TEXT,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
        """)
        self.conn.commit()

    def save_report(self, username, startup_name, description, category, scores_dict, total_score, percentage, status):
        self.cursor.execute("""
        INSERT INTO reports
        (username, startup_name, description, category, market_demand, innovation, competition,
        scalability, feasibility, revenue_potential, total_score, percentage, status)
        VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?)
        """, (
            username, startup_name, description, category,
            scores_dict.get("Market Demand", 0),
            scores_dict.get("Innovation", 0),
            scores_dict.get("Competition", 0),
            scores_dict.get("Scalability", 0),
            scores_dict.get("Feasibility", 0),
            scores_dict.get("Revenue Potential", 0),
            total_score, percentage, status
        ))
        self.conn.commit()

    def get_all_reports(self):
        self.cursor.execute("SELECT market_demand, innovation, competition, scalability, feasibility, revenue_potential, status FROM reports")
        return self.cursor.fetchall()

    def view_reports(self, username=None):
        if username:
            self.cursor.execute("SELECT id, username, startup_name, category, total_score, percentage, status, timestamp FROM reports WHERE username =? ORDER BY id DESC", (username,))
        else:
            self.cursor.execute("SELECT id, username, startup_name, category, total_score, percentage, status, timestamp FROM reports ORDER BY id DESC")

        rows = self.cursor.fetchall()

        if not rows:
            print("No reports found")
            return

        print("\n" + "="*100)
        print(f"{'ID':<4} {'User':<12} {'Startup':<15} {'Category':<12} {'Score':<8} {'%':<8} {'Status':<15} {'Date'}")
        print("="*100)

        for row in rows:
            id, user, startup, cat, score, perc, status, timestamp = row
            date = timestamp.split()[0]
            print(f"{id:<4} {user:<12} {startup:<15} {cat:<12} {score:<8} {perc:<8.2f} {status:<15} {date}")
        print("="*100)

    def export_to_excel(self, filename="startup_reports.xlsx"):
        """Export all reports to Excel"""
        df = pd.read_sql_query("SELECT * FROM reports ORDER BY id DESC", self.conn)

        df.columns = ['ID', 'Username', 'Startup Name', 'Description', 'Category',
                      'Market Demand', 'Innovation', 'Competition', 'Scalability',
                      'Feasibility', 'Revenue Potential', 'Total Score', 'Percentage %',
                      'Status', 'Timestamp']

        df.to_excel(filename, index=False, sheet_name='All Reports')
        print(f"\n📊 Excel exported: {filename}")
        print(f"Total records: {len(df)}")
        return filename

    def delete_report(self, report_id):
        """Admin: Delete a specific report by ID"""
        self.cursor.execute("DELETE FROM reports WHERE id =?", (report_id,))
        self.conn.commit()