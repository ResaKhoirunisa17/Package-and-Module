def add_grade():

    student = input("Student name: ")
    grade = input("Grade: ")

    with open("data/grades.txt", "a") as file:
        file.write(student + " - " + grade + "\n")

    print("Grade addes successfully")

def view_grades():
        
    try:

        with open("data/grades.txt", "r") as file:
            
            print("\n===== GRADES =====")

            for line in file:
                print(line.strip())

    except FileNotFoundError:

        print("No grade data found")
