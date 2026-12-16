print('welcome to the student data organizer')
print('select option')
print('1.add student')
print('2.display all student')
print('3.update student information')
print('4.delete student')
print('5.display subjects offered')
print('6.exit')

if 'students' not in globals():
    students = []
if 'students_dict' not in globals():
    students_dict = {}
if 'offered_subjects' not in globals():
    offered_subjects = set()

choice = input("enter your choice: ").strip()

if choice == "1":
    student_id = input("enter student id: ").strip()
    name = input("enter student name: ").strip()
    age = int(input("enter student age: "))
    grade = input("enter student grade: ").strip()
    dob = input("enter date of birth: ").strip()
    subject = input("enter subject: ").strip()

    id_dob = (student_id, dob)
    student = [name, student_id, age, grade, dob, subject, id_dob]
    students.append(student)

    students_dict[student_id] = {
        "id_dob": id_dob,
        "name": name,
        "age": age,
        "grade": grade,
        "subject": subject
    }

    if subject:
        offered_subjects.add(subject)

    print("\nstudent added successfully!")
    print("\nstudent details:")
    print(f"id: {student[1]} | name: {student[0]} | age: {student[2]}")
    print("grade: {} | dob: {} | subject: {}".format(student[3], student[4], student[5]))

elif choice == "2":
    if not students:
        print("\nno student records found.")
    else:
        print("\n---all students---")
        for index, student in enumerate(students, start=1):
            print(f"\nStudent #{index}:")
            print(f"id: {student[1]}")
            print(f"name: {student[0]}")
            print(f"age: {student[2]}")
            print(f"grade: {student[3]}")
            print(f"dob: {student[4]}")
            print(f"subject: {student[5]}")

elif choice == "3":
    if not students:
        print('no student records found to update')
    else:
        upd_id = input('enter student id to update: ').strip()
        found = False
        for student in students:
            if student[1] == upd_id:
                found = True
                print(f"updating record for {student[0]} (press enter to keep current values):")
                
                new_name = input(f"name [{student[0]}]: ").strip()
                if new_name:
                    student[0] = new_name
                
                new_age = input(f"age [{student[2]}]: ").strip()
                if new_age:
                    student[2] = int(new_age)
                
                new_grade = input(f"grade [{student[3]}]: ").strip()
                if new_grade:
                    student[3] = new_grade
                
                new_dob = input(f"dob [{student[4]}]: ").strip()
                if new_dob:
                    student[4] = new_dob
                
                new_subject = input(f"subject [{student[5]}]: ").strip()
                if new_subject:
                    student[5] = new_subject
                    offered_subjects.add(new_subject)
                
                # Keep students_dict synchronized
                students_dict[upd_id] = {
                    "id_dob": student[6],
                    "name": student[0],
                    "age": student[2],
                    "grade": student[3],
                    "subject": student[5]
                }
                print("student information updated successfully!")
                break
        if not found:
            print('student id not found.')

elif choice == '4':
    if not students:
        print('no student records found to delete')
    else:
        del_id = input('enter student id to delete: ').strip()
        found = False
        for student in students:
            if student[1] == del_id:
                students.remove(student)
                if del_id in students_dict:
                    del students_dict[del_id]
                found = True
                print(f"student {student[0]} (id: {del_id}) deleted successfully!")
                break
        if not found:
            print("student id not found.")

elif choice == '5':
    if not offered_subjects:
        print("no student records found, so no subjects are available yet.")
    else:
        print("\n--subjects offered--")
        for idx, subject in enumerate(sorted(list(offered_subjects)), start=1):
            print(f"{idx}. {subject}")
                       
elif choice == '6':
    print("goodbye")
