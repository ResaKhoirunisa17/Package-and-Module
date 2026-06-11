def generate_report():

    print("\n===== ACADEMIC REPORT =====")

    print("\nStudents")

    try:

        with open("data/students.txt", "r") as file:

            for line in file:
                print(line.strip())

    except FileNotFoundError:

        print("No students found")


    print("\nCourses")

    try:

        with open("data/courses.txt", "r") as file:

            for line in file:
                print(line.strip())

    except FileNotFoundError:

        print("No courses found")


    print("\nGrades")

    try:

        with open("data/grades.txt", "r") as file:

            for line in file:
                print(line.strip())

    except FileNotFoundError:

        print("No grades found")