import sqlite3

def init_db():
    conn = sqlite3.connect('cinema.db')
    cursor = conn.cursor()

    # ۱. فعال کردن Foreign Key
    cursor.execute("PRAGMA foreign_keys = ON;")

    # ۲. ایجاد جدول‌ها در صورت عدم وجود
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS Movies (
            movie_id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            genre TEXT,
            duration INTEGER
        )
    ''')

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS ShowTimes (
            showtime_id INTEGER PRIMARY KEY AUTOINCREMENT,
            movie_id INTEGER,
            time TEXT NOT NULL,
            FOREIGN KEY (movie_id) REFERENCES Movies (movie_id) ON DELETE CASCADE
        )
    ''')

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS Reservations (
            reservation_id INTEGER PRIMARY KEY AUTOINCREMENT,
            showtime_id INTEGER,
            seat TEXT NOT NULL,
            customer_name TEXT NOT NULL,
            FOREIGN KEY (showtime_id) REFERENCES ShowTimes (showtime_id) ON DELETE CASCADE
        )
    ''')

    # ۳. پاکسازی داده‌های قبلی برای جلوگیری از تداخل
    cursor.execute("DELETE FROM Reservations")
    cursor.execute("DELETE FROM ShowTimes")
    cursor.execute("DELETE FROM Movies")
    
    # ۴.  ریست کردن شمارنده AUTOINCREMENT دیتابیس
    try:
        cursor.execute("DELETE FROM sqlite_sequence WHERE name IN ('Movies', 'ShowTimes', 'Reservations')")
    except sqlite3.OperationalError:
        # اگر دیتابیس تازه ساخته شده باشد این جدول ممکن است وجود نداشته باشد که مشکلی نیست
        pass
    
    movies_data = [
        ('Inception', 'Sci-Fi', 148),       # movie_id: 1
        ('Interstellar', 'Sci-Fi', 169),    # movie_id: 2
        ('The Dark Knight', 'Action', 152), # movie_id: 3
        ('Coco', 'Animation', 105)          # movie_id: 4
    ]
    cursor.executemany("INSERT INTO Movies (title, genre, duration) VALUES (?, ?, ?)", movies_data)

    showtimes_data = [
        (1, '1405/02/15 16:00'),  # showtime_id: 1 (برای فیلم 1)
        (1, '1405/02/15 19:30'),  # showtime_id: 2 (برای فیلم 1)
        (2, '1405/02/16 18:00'),  # showtime_id: 3 (برای فیلم 2)
        (2, '1405/02/16 21:30'),  # showtime_id: 4 (برای فیلم 2)
        (3, '1405/02/15 22:00'),  # showtime_id: 5 (برای فیلم 3)
    ]
    cursor.executemany("INSERT INTO ShowTimes (movie_id, time) VALUES (?, ?)", showtimes_data)

    reservations_data = [
        (1, 'A1', 'Fariba Namiranian'), # سانس ۱، صندلی A1 پر است
        (1, 'A2', 'َُZargl Kanani'),     # سانس ۱، صندلی A2 پر است
        (3, 'B10', 'Samin Zarei')      # سانس ۳، صندلی B10 پر است
    ]
    cursor.executemany("INSERT INTO Reservations (showtime_id, seat, customer_name) VALUES (?, ?, ?)", reservations_data)
        
    conn.commit()
    conn.close()

if __name__ == '__main__':
    init_db()
    print("Database (cinema.db) created and RESET successfully without any errors.")