import sqlite3
# import tkinter as tk

conn = sqlite3.connect("student_result_management.db")

cursor = conn.cursor()

def yes_or_no():
    f = 0
    us = input("Enter 'y' to continue and 'n' to exit (y/n): ")
    us = us.capitalize()
    if us in ['Y','N']:
        if us == 'Y':
            f = 0
        else:
            f = 1
    else:
        f = 3
    return f 

def safe_string():
    while True:
        us = input("Input: ")
    pass

def insert_column(table,column,value):
    try:
        cursor.execute(f"INSERT INTO {table} ({column}) VALUES ('{value}');")
        return True
    except Exception as e:
        print("Error occurred!!")
        print(e)
        return False
    
def select_column(table,column):
    try:
        cursor.execute(f"SELECT {column} FROM {table};")
        res = cursor.fetchall()
        return(res)
    except Exception as e:
        print("Error occurred!!")
        print(e)


def select_value(table,column,condition,value):
    try:
        cursor.execute(f"SELECT {column} FROM {table} WHERE {condition} = '{value}';")
        res = cursor.fetchone()
        return(res)
    except Exception as e:
        print("Error occurred!!")
        print(e)

def delete_row(table, column, value):
    try:
        cursor.execute(f'DELETE FROM {table} WHERE {column} = "{value}";')
        return True
    except Exception as e:
        print("Error occurred!!")
        print(e)
        return False

def check_student(student_name):
    res = select_column('students','name')
    if (student_name,) in res:
        return True
    else:
        return False

def check_rolno(rollno):
    res = select_column('students','roll_no')
    if (rollno,) in res:
        return True
    else:
        return False

def login():
    f = True
    username = ''
    while f:
        userinp1= input("Enter username: ")
        username_column = select_column('users','username')
        if (userinp1,) in username_column:
            print(1)
            username = userinp1
            break
        else:
            print("user not registered")
            us = yes_or_no()
            if us == 0:
                continue
            elif us == 1:
                f = False
                break
            else:
                print("Enter a valid input")
    while f:
        userinp2 = input("Enter password: ")
        userpass = select_value('users','password','username',username)
        if userinp2 == userpass[0]:
            print("Login successfull")
            f = True
            break
        else:
            print("Incorrect Password!!")
            us = yes_or_no()
            if us == 0:
                continue
            elif us == 1:
                f = False
                break
            else:
                print("Enter a valid input")
    role = select_value('users','role','username',username)
    return (f, username, role )

def add_user():
    print("Enter user details")
    id = ''
    while True: 
        id = input("Enter username: ")
        user_name_column = select_column('users','username')
        if (id,) in user_name_column:
            print("User already exists!")
            us = yes_or_no()
            if us == 0:
                continue
            elif us == 1:
                break
            else:
                print("Enter a valid input")
            continue
        else:
            print("valid")
            break
    password = ''
    while True:
        pass1 = input("Enter password: ")
        pass2 = input("Confirm password: ")
        if pass1 == pass2:
            password = pass1
            break
        else:
            us = yes_or_no()
            if us == 0:
                continue
            elif us == 1:
                break
            else:
                print("Enter a valid input")
    print("  ROLES ")
    print("1 for admin")
    print("2 for teacher")
    print("3 for student")
    roles = ['admin', 'teacher', 'student']
    role = int(input("Enter your role ('1' or '2' or '3'): "))
    try:
        cursor.execute(f"INSERT INTO users (username, password, role) VALUES ('{id}', '{password}', '{roles[role - 1]}');")
    except Exception as e:
        print("Error occurred!!")
        print(e)

def remove_user():
    print("Enter user details")
    id = ''
    while True: 
        userinp1 = input("Enter username: ")
        user_name_column = select_column('users','username')
        if (userinp1,) in user_name_column:
            id = userinp1
            print(id)
            break
        else:
            print("Invalid Username")
            continue
    password = select_value('users','password','username',id)
    while True:
        userinp2 = input("Enter Password: ")
        if password[0] == userinp2:
            res = delete_row('users','username',id)
            if res:
                print("User deleted succesfully")
                break
            else:
                continue
        else:
            print("Incorrect password!")
            us = yes_or_no()
            if us[0]:
                continue
            elif us[1]:
                print("EXIT")
                break
            else:
                print(us[3])

def view_users():
    pass

def add_student():
    print("Enter student details")
    name = input("Name: ")
    roll_no = ''
    while True:
        us = input("Enter student roll no")
        if check_rolno(us):
            print("Roll no already exists")
            continue
        else:
            roll_no = us
            break
    class_name = input("Semester: ")
    try:
        cursor.execute(f"INSERT INTO students (name, roll_no, class_name) VALUES ('{name}', '{roll_no}', '{class_name}');")
    except Exception as e:
        print("Error occurred!!")
        print(e)
  
def remove_student():
    print("Enter student details")
    while True: 
        userinp1 = input("Enter student name: ")
        user_name_column = select_column('students','name')
        if (userinp1,) in user_name_column:
            roll_no = input("Roll no: ")
            try:
                cursor.execute(f'DELETE FROM students WHERE roll_no = {roll_no} ;')
                print("Student record removed successfully")
            except Exception as e:
                print("Error occurred!!")
                print(e)
        else:
            print("Student name not present in database")
            continue

def view_students():
    pass

def upload_marks():
    print("Enter student details")
    student_name = ''
    while True: 
        userinp1 = input("Enter student name: ")
        user_name_column = select_column('students','name')
        if (userinp1,) in user_name_column:
            student_name = userinp1
            break
        else:
            print("Student name not present in database")
            continue
    roll_no = int(input("Enter roll no: "))
    subject_name = ''
    while True: 
        userinp2 = input("Enter student name: ")
        user_name_column = select_column('subjects','subject_name')
        if (userinp2,) in user_name_column:
            subject_name = userinp2
            break
        else:
            print("Enter valid subject!")
            continue
    cursor.execute(f"SELECT * FROM subjects WHERE subject_name = '{subject_name}'")
    res = cursor.fetchall()
    print(res)
    while True:
        try:
            internal = 0
            us = int(input(f"Marks obtained in internal (total {res[0][2]}): "))
            if us > res[0][2]:
                print("Obtained marks can not be bigger than total marks")
                continue
            else:
                internal = us
                break
        except:
            print("Enter valid input")
            continue
    
    while True:
        try:
            theory = 0
            us = int(input(f"Marks obtained in theory (total {res[0][3]}): "))
            if us > res[0][3]:
                print("Obtained marks can not be bigger than total marks")
                continue
            else:
                theory = us
                break
        except:
            print("Enter valid input")
            continue
    while True:
        try:
            practical = 0
            us = int(input(f"Marks obtained in practical (total {res[0][4]}): "))
            if us > res[0][4]:
                print("Obtained marks can not be bigger than total marks")
                continue
            else:
                practical = us
                break
        except:
            print("Enter valid input")
            continue  
    try:
        cursor.execute(f"INSERT INTO marks (student_name, roll_no, subject, obt_int, obt_theory, obt_practical) VALUES ('{student_name}', '{roll_no}','{subject_name}', '{internal}', '{theory}', '{practical}');")
        print("Marks uploaded successfully")

    except Exception as e:
        print("Error occurred!!")
        print(e)

def update_marks():
    while True:
        rollno = 0
        us = input("Enter student name: ")
        if check_student(us):
            us = input("Enter student roll no: ")
            if check_rolno(us):
                rollno = us
                break
            else:
                print("Invalid roll no")
        else:
            print("Invalid name")
            continue     
    modes = ['internal','theory','practical']
    act_modes = ['obt_int', 'obt_theory', 'obt_practical'] 
    for i in range(0,3):
        print(f"Enter '{i}' to update {modes[i]} marks")
    us = int(input("your input: "))
    mode = act_modes[us]
    marks = int(input("Enter new marks: "))
    try:
        cursor.execute(f"UPDATE marks SET {mode} = '{marks}' WHERE roll_no = '{rollno}';")
        print("Marks updated successfully")
    except Exception as e:
        print(e)
        print("Error in updation!")

def view_marks():
    cursor.execute("SELECT * FROM marks")
    res = cursor.fetchall()
    print(res)
    print("sl no /t student name /t roll no /t subject name /t IN /t PR TH /t Total")
    # for i in res:
    #     for j in i:
    #         print(f"")

def calculate_result():
    pass

def add_teacher():
    pass
def remove_teacher():
    userinp = input("Enter teacher name: ")
    f = delete_row('subjects', 'subject_name',userinp)
    if f:
        print("Row deleted successfully")
def view_teachers():
    pass
def add_exam():
    pass
def remove_exam():
    pass
def view_exams():
    pass

def add_subject():
    subject_name = input("Enter sunject name: ")
    internal = int(input("Total marks in internal: "))
    theory = int(input("Total marks in theory: "))
    practical = int(input("Total marks in practical: "))
    total = internal + theory + practical
    try:
        cursor.execute(f"INSERT INTO subjects (subject_name, internal, theory, practical, total) VALUES ('{subject_name}', '{internal}', '{theory}', '{practical}', '{total}');")
    except Exception as e:
        print("Error occurred!!")
        print(e)

def remove_subject():
    userinp = input("Enter subject name: ")
    f = delete_row('subjects', 'subject_name',userinp)
    if f:
        print("Row deleted successfully")

def view_subjects():
    cursor.execute(" SELECT * FROM subjects")
    res = cursor.fetchall()
    print(res)
    print('sl. no /t Subject name')
    for i in res:
        pass


def results(option):
    if option == 1:
        update_marks()
    elif option == 2:
        upload_marks()
    elif option == 3:
        view_marks()
    elif option == 4:
        calculate_result()
    else:
        print("Invalid")

def students(option):
    if option == 1:
        add_student()
    elif option == 2:
        remove_student()
    elif option == 3:
        view_students()
    else:
        print("Invalid")

def subjects(option):
    if option == 1:
        add_subject()
    elif option == 2:
        remove_subject()
    elif option == 3:
        view_subjects()
    else:
        print("Invalid")
    
def users(option):
    if option == 1:
        add_user()
    elif option == 2:
        remove_user()
    elif option == 3:
        view_users()
    else:
        print("Invalid")

def teachers(option):
    if option == 1:
        add_teacher()
    elif option == 2:
        remove_teacher()
    elif option == 3:
        view_teachers()
    else:
        print("Invalid")

def exams(option):
    pass

def for_students():
    querries = [
                    'CHECK RESULTS',
                    'VIEW STUDENTS',
                    'VIEW TEACHERS',
                    'VIEW SUBJECTS',
                    'VIEW EXAMS'
                ]
    for i in range(1,len(querries) + 1):
        print(f"press '{i}' for {querries[i-1]}")
    while True:
        try:
            us = int(input("Your input: "))
        except:
            print("Invalid")
        if us == 1:
            calculate_result()
        elif us == 2:
            view_students()
        elif us == 3:
            view_teachers()
        elif us == 4:
            view_subjects()
        elif us == 5:
            view_exams()
        else:
            print("Enter a value from 1 to 4")
            continue
def for_teachers():
    querries = [
                    'RESULTS',
                    'STUDENTS',
                    'TEACHERS',
                    'SUBJECTS',
                    'EXAMS',
                    'STUDENTS',
                    'SUBJECT'
                    'MARKS',
                ]
    for i in range(1,len(querries) + 1):
        print(f"PRESS '{i}' FOR {querries[i-1]}")
    while True:
        try:
            us = int(input("Your input: "))
        except:
            print("Invalid")
        if us == 1: #marks
            options = ['ULOAD MARKS', 'UPDATE MARKS', 'CHECK RESULT']
            for i in range(1,4):
                print(f"press '{i}' to {options[i-1]}")
            us = int(input("1 2 3: "))
            results(us)
        elif us == 2: #students
            options = ['ADD STUDENT', 'REMOVE SUTDENT', 'VIEW STUDENTS']
            for i in range(1,4):
                print(f"press '{i}' to {options[i-1]}")
            us = int(input("(1 or 2 or 3): "))
def for_admins():
    querries = [
                    'RESULTS',
                    'STUDENTS',
                    'TEACHERS',
                    'SUBJECTS',
                    'EXAMS',
                    'STUDENTS',
                    'SUBJECT'
                    'MARKS',
                ]
    for i in range(1,len(querries) + 1):
        print(f"PRESS '{i}' FOR {querries[i-1]}")
    while True:
        try:
            us = int(input("Your input: "))
        except:
            print("Invalid")
        if us == 1: #marks
            options = ['ULOAD MARKS', 'UPDATE MARKS', 'CHECK RESULT']
            for i in range(1,4):
                print(f"press '{i}' to {options[i-1]}")
            us = int(input("1 2 3: "))
            results(us)
        elif us == 2: #students
            options = ['ADD STUDENT', 'REMOVE SUTDENT', 'VIEW STUDENTS']
            for i in range(1,4):
                print(f"press '{i}' to {options[i-1]}")
            us = int(input("(1 or 2 or 3): "))


# is_running = False
is_running = True
# root = tk.Tk()

#main loop
while is_running:
    # label = tk.Label(root, text="Application is Rinning!")
    # label.pack()
    print("Enter 1 for login or 2 for exit")
    # button = tk.Button(root, text="Stop", width=25, command=root.destroy)
    # button.pack()
    # root.mainloop()
    usr_inp1 = int(input("[1 or 2]: "))
    if usr_inp1 == 1:
        log = login()
        print(log)
        print (log)
        if log[0]:
            print("username:",log[1])
            print("role:",log[2])
            if log[2][0] == 'student':
                for_students()
            elif log[2][0] == 'teacher':
                teachers()
            else:
                for_admins()
    elif usr_inp1 == 2:
        is_running = False
    else:
        print("Enter a valid input!")
# add_user()
# root.mainloop()


while True:
    view_marks()
    inp = int(input("1: "))
    if inp == 1:
        continue
    else:
        break


conn.commit()
conn.close()