#STUDENT MANAGEMENT SYSTEM

import sqlite3 

db = sqlite3.connect("students.db")  
cursor = db.cursor()                 


cursor.execute

db.commit()  

def ask_number(question):            
    while True:                        
        answer = input(question)     
        if answer.isdecimal():        
            return int(answer)         
        print("Please type a number.") 

def add_student():                     
    name = input("Name: ").strip()     
    if not name:                    
        print("Name cannot be empty.") 
        return                         
    age = ask_number("Age: ")          
    course = input("Course: ")       
    cursor.execute(                   
        "INSERT INTO students (name, age, course) VALUES (?, ?, ?)",
        (name, age, course))
    db.commit()                      
    print("Student added!")           

def view_students():                  
    cursor.execute("SELECT * FROM students")  
    rows = cursor.fetchall()           
    if not rows:                       
        print("No students yet.")      
    for row in rows:                 
        print(f"ID: {row[0]} | Name: {row[1]} | Age: {row[2]} | Course: {row[3]}")


def search_student():                  
    name = input("Name to search: ")   
    cursor.execute("SELECT * FROM students WHERE name LIKE ?", (f"%{name}%",)) 
    rows = cursor.fetchall()          
    if not rows:                       
        print("Not found.")          
    for row in rows:                 
        print(row)


def update_student():                  
    student_id = ask_number("ID to update: ")  
    age = ask_number("New age: ")              
    course = input("New course: ")             
    cursor.execute("UPDATE students SET age = ?, course = ? WHERE id = ?",
                   (age, course, student_id))  
    db.commit()                                
    print("Updated!" if cursor.rowcount else "ID not found.")  


def delete_student():                 
    student_id = ask_number("ID to delete: ")  
    cursor.execute("DELETE FROM students WHERE id = ?", (student_id,))  
    db.commit()                       
    print("Deleted!" if cursor.rowcount else "ID not found.")


while True:                          
    print("\n1.Add  2.View  3.Search  4.Update  5.Delete  6.Exit")
    choice = input("Choose: ")         
    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        search_student()
    elif choice == "4":
        update_student()
    elif choice == "5":
        delete_student()
    elif choice == "6":
        break                          
    else:
        print("Pick 1 to 6.")         

db.close()                            
print("Bye!")                          