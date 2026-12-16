print('welcome to the student data organizer')
print('select option')
print('1.add student')
print('2.display all student')
print('3.update student information')
print('4.delete student')
print('5.display subjects offered')
print('6.exit')

students = []
students_dict = {}
offered_subjects = set()
choice = input("enter your choice")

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
        print("\n no student records found.")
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
elif choice =="3":
      if not student:
          print('no student recoerds found to update')
          upd_id=input('enter studnet id to update')
          found=false
          for student in students:
              if student[0]==upd_id:
                  found=true
                  print(f"updating record for {student[1]}(press enter to keep current values):")
                  new_name=input(f"name[{student[1]}:").strip()
                  if new_name:
                      student[1]=new_name
                 new_age = input(f"age[{student[2]}]:").strip()
                     if new_age:
                      student[2] = int(new_age)
                  new_grade=input(f"grade[{student[3]}:").strip()
                  if new_grade:
                      student(3)=new_grade
                    new_dob=input(f"dob[{student[4]}:").strip()
                  if new_dob:
                    student(4)=input(new_dob)
                    new_subject=(f"subeject[{student[5]}:").strip()
                    if new_subject:
                        student(5)=input(new_subject)
                    print("student information update successfull!:")
                    break
                if not found:
                    print('student id not found.')
                    elif choice=='4':
                        if not students:
                            print('no student records found to delete')
                            else
                            del_id=input('enter student id to delete:').strip()
                            found=false
                   for student in students:
                       if student[0]==del_id:
                           students.remove(student)
                           found=true
                           print(f"studnet{student[1]}(id:{del_id})deleted succesfully!")
                           break
                        if not found
                        print("student id not found.")
                  elif choice=='5':
                      if not students:
                          print("no student records found,so no subjcts are available yet.")
                          else:
                              subjcts=[]
                              for student in students:
                                  subjct=student[5]5,strip()
                                  if subject and subject not in subjects:
                                      subjects.append(subject)
                   print("\n--subjects offered--")
                   for idx,subject in enumerate(subejct,start=1):
                       print(f"{idx}.{subject}")
                       
elif choice=='6':
    print("gud bye")
    break


                                      
                                
                    
                    
                    
                    
             
          




























            
