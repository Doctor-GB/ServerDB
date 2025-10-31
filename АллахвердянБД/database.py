# database.py
import sqlite3
from datetime import datetime

class RobotRepairDB:
    def __init__(self, db_name="robot_repair.db"):
        self.db_name = db_name
        self.init_db()

    def get_connection(self):
        return sqlite3.connect(self.db_name)

    def init_db(self):
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS robots (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL UNIQUE,
                    model TEXT NOT NULL,
                    status TEXT DEFAULT 'active'
                )
            ''')
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS repairs (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    robot_id INTEGER NOT NULL,
                    location TEXT NOT NULL,
                    issue TEXT NOT NULL,
                    repair_date TEXT NOT NULL,
                    status TEXT DEFAULT 'pending',
                    FOREIGN KEY (robot_id) REFERENCES robots(id) ON DELETE CASCADE
                )
            ''')
            conn.commit()

    # Роботы
    def add_robot(self, name, model):
        with self.get_connection() as conn:
            cursor = conn.cursor()
            try:
                cursor.execute("INSERT INTO robots (name, model) VALUES (?, ?)", (name, model))
                conn.commit()
                return cursor.lastrowid
            except sqlite3.IntegrityError:
                print("❌ Робот с таким именем уже существует!")
                return None

    def get_all_robots(self):
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM robots")
            return cursor.fetchall()

    def update_robot(self, robot_id, name=None, model=None, status=None):
        with self.get_connection() as conn:
            cursor = conn.cursor()
            updates = []
            params = []
            if name:
                updates.append("name = ?")
                params.append(name)
            if model:
                updates.append("model = ?")
                params.append(model)
            if status:
                updates.append("status = ?")
                params.append(status)
            if not updates:
                return False
            params.append(robot_id)
            query = f"UPDATE robots SET {', '.join(updates)} WHERE id = ?"
            cursor.execute(query, params)
            conn.commit()
            return cursor.rowcount > 0

    def delete_robot(self, robot_id):
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM robots WHERE id = ?", (robot_id,))
            conn.commit()
            return cursor.rowcount > 0

    # Ремонты
    def add_repair(self, robot_id, location, issue):
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('''
                INSERT INTO repairs (robot_id, location, issue, repair_date)
                VALUES (?, ?, ?, ?)
            ''', (robot_id, location, issue, datetime.now().strftime("%Y-%m-%d %H:%M:%S")))
            conn.commit()
            return cursor.lastrowid

    def get_repairs_by_robot(self, robot_id):
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM repairs WHERE robot_id = ?", (robot_id,))
            return cursor.fetchall()

    def update_repair_status(self, repair_id, status):
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("UPDATE repairs SET status = ? WHERE id = ?", (status, repair_id))
            conn.commit()
            return cursor.rowcount > 0

    def delete_repair(self, repair_id):
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM repairs WHERE id = ?", (repair_id,))
            conn.commit()
            return cursor.rowcount > 0