import sqlite3

db = sqlite3.connect("student.db")
db.execute("CREATE TABLE IF NOT EXISTS s(roll, name)")
db.execute("INSERT INTO s VALUES(6525, 'Raisa')")
db.execute("UPDATE s SET name='Raisa' WHERE roll=6525")
db.commit()
print(db.execute("SELECT * FROM s WHERE roll=6525").fetchone())
