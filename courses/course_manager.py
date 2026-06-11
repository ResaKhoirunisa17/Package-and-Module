def add_course():
    
    course = input("Enter course name: ")

    with open("data/courses.txt", "a") as file:
        file.write(course + "\n")

    print("Course added successsfully")

def view_courses():

    try:

        with open("data/courses.txt", "r") as file:

            print("\n===== COURSES =====")

            for line in file:
                print(line.strip())

    except FileNotFoundError:

        print("No course data found")
        