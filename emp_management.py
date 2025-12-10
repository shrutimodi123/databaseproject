import mysql.connector

def connectDB():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="office"
    )

def insert_employee():
    name = input("Enter Employee Name: ")
    dept = input("Enter Department: ")
    salary = int(input("Enter Salary: "))

    con = connectDB()
    cur = con.cursor()
    cur.execute("INSERT INTO employees(name, department, salary) VALUES (%s, %s, %s)",
                (name, dept, salary))
    con.commit()
    con.close()
    print("Employee added successfully!\n")

def view_employees():
    con = connectDB()
    cur = con.cursor()
    cur.execute("SELECT * FROM employees")
    data = cur.fetchall()
    con.close()

    print("\n--- Employee Records ---")
    for row in data:
        print(f"ID: {row[0]}, Name: {row[1]}, Dept: {row[2]}, Salary: {row[3]}")
    print()

def menu():
    while True:
        print("------ Employee Management ------")
        print("1. Add Employee")
        print("2. View Employees")
        print("3. Exit")
        choice = input("Enter choice: ")

        if choice == "1":
            insert_employee()
        elif choice == "2":
            view_employees()
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice! Try again.\n")

menu()