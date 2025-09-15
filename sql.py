import sqlite3

connection = sqlite3.connect('employee.db')

cursor = connection.cursor()

table_info = """
CREATE table Employee(Name VARCHAR(25), Age INT, Department VARCHAR(25), 
Role VARCHAR(25), Experience INT);
"""

cursor.execute(table_info)

cursor.execute("INSERT INTO Employee VALUES('John Doe', 30, 'Engineering', 'Software Engineer', 5);")
cursor.execute("INSERT INTO Employee VALUES('Jane Smith', 28, 'Marketing', 'Marketing Manager', 4);")
cursor.execute("INSERT INTO Employee VALUES('Alice Johnson', 35, 'HR', 'HR Specialist', 10);")
cursor.execute("INSERT INTO Employee VALUES('Bob Brown', 40, 'Sales', 'Sales Executive', 15);")
cursor.execute("INSERT INTO Employee VALUES('Charlie Davis', 32, 'Engineering', 'DevOps Engineer', 7);")
cursor.execute("INSERT INTO Employee VALUES('Eve Wilson', 29, 'Design', 'UX Designer', 3);")
cursor.execute("INSERT INTO Employee VALUES('Frank Miller', 45, 'Management', 'Project Manager', 20);")
cursor.execute("INSERT INTO Employee VALUES('Grace Lee', 27, 'Engineering', 'Data Scientist', 2);")

print("Table created and data inserted successfully.")
data=cursor.execute("SELECT * FROM Employee;").fetchall()

for row in data:
    print(row)

connection.commit()
connection.close()