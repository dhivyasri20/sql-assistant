import sqlite3, re

db = sqlite3.connect("students.db")
cur = db.cursor()
cur.execute("CREATE TABLE IF NOT EXISTS students (id INTEGER, name TEXT, dept TEXT, marks INTEGER)")
if not cur.execute("SELECT 1 FROM students").fetchone():
    cur.executemany("INSERT INTO students VALUES (?,?,?,?)",
        [(1,"Sri","AIDS",85),(2,"Ravi","CSE",72),(3,"Priya","AIDS",91),(4,"Kumar","ECE",64)])
    db.commit()

def to_sql(q):
    q = q.lower()
    n = re.findall(r"\d+", q)
    if "count" in q: return "SELECT COUNT(*) FROM students", "Counts all students."
    if "average" in q: return "SELECT AVG(marks) FROM students", "Finds the average marks."
    if "top" in q:
        k = n[0] if n else 3
        return f"SELECT * FROM students ORDER BY marks DESC LIMIT {k}", f"Shows the top {k} students by marks."
    if "above" in q and n: return f"SELECT * FROM students WHERE marks > {n[0]}", f"Students with marks above {n[0]}."
    if "below" in q and n: return f"SELECT * FROM students WHERE marks < {n[0]}", f"Students with marks below {n[0]}."
    if "show" in q or "all" in q: return "SELECT * FROM students", "Shows all students."
    return None, None

while True:
    q = input("\nAsk a question (or type exit): ")
    if q == "exit": break
    sql, why = to_sql(q)
    if not sql:
        print("Sorry, I don't understand.")
        continue
    print("SQL:", sql, "\nMeaning:", why)
    for r in cur.execute(sql): print(r)