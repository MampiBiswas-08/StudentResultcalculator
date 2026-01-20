
students = []       
passed_students = [] 

def factorial(n):
    fact = 1
    i = 1
    while i <= n:
        fact = fact * i
        i += 1
    return fact


count = 1

while True:
    print("\nEnter details for Student", count)

    student_id = input("Enter Student ID: ")
    student_name = input("Enter Student Name: ")

    try:
        total_subjects = int(input("Enter number of subjects: "))
        if total_subjects <= 0:
            print("Invalid number of subjects!")
            continue
    except:
        print("Please enter a valid number!")
        continue

    marks = []
    i = 1

    while i <= total_subjects:
        try:
            mark = int(input(f"Enter marks for subject {i}: "))
            if mark < 0 or mark > 100:
                print("Marks must be between 0 and 100")
                continue
            marks.append(mark)
            i += 1
        except:
            print("Invalid mark! Enter numbers only.")

    average = sum(marks) / total_subjects

    if average >= 40:
        result = "Pass"
    else:
        result = "Fail"

    student = {
        "id": student_id,
        "name": student_name,
        "marks": marks,
        "average": average,
        "result": result,
        "subjects": total_subjects
    }

    students.append(student)

    if result == "Pass":
        passed_students.append(student)

    count += 1

    choice = input("\nDo you want to add another student? (yes/no): ")
    if choice.lower() == "no":
        break


# Compare first two students (if available)
if len(students) >= 2:
    if students[0]["average"] > students[1]["average"]:
        topper = students[0]["name"]
    else:
        topper = students[1]["name"]
else:
    topper = "Not enough students to compare"


# Display Report
print("\n------ STUDENT REPORT ------")

for s in students:
    print("Student ID:", s["id"])
    print("Name:", s["name"])
    print("Marks:", s["marks"])
    print("Average:", s["average"])
    print("Result:", s["result"])
    print("Factorial of Subjects:", factorial(s["subjects"]))
    print("---------------------------")

