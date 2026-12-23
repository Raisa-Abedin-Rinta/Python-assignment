import sqlite3

db = sqlite3.connect("student.db")
db.execute("CREATE TABLE IF NOT EXISTS s(roll, name)")
db.execute("INSERT INTO s VALUES(?, ?)", (input("Roll: "), input("Name: ")))
db.commit()
print(db.execute("SELECT * FROM s WHERE roll=?", (input("Search roll: "),)).fetchone())
