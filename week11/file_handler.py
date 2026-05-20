def save_student(student):
    # Indented 4 spaces to be inside the function
    with open("students.txt", "a") as file:
        # Indented another 4 spaces to be inside the "with" block
        file.write(student.student_id + "," + student.name + "," + student.course + "\n")

def view_students():
    # Indented 4 spaces to be inside the function
    try:
        with open("students.txt", "r") as file:
            for line in file:
                # Unpacks the comma-separated values into three variables
                student_id, name, course = line.strip().split(",")
                print(student_id, name, course)
    except FileNotFoundError:
        print("No records found.")
        #ISM