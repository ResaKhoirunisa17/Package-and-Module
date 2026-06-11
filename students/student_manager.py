from students.validation import validate_name


def add_student():

    name = input("Enter student name: ")

    if validate_name(name):

        with open("data/students.txt", "a") as file:
            file.write(name + "\n")

        print("Student addes succesfully")

    else:

        print("invalid student name")

def view_students():

    try:

        with open("data/students.txt", "r") as file:

            print("\n===== STUDENTS =====")

            for line in file:
                print(line.strip())

    except FileNotFoundError:

        print("No student data found")