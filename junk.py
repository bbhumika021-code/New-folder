print(      'WELCOME TO STUDENT GRADE MANAGEMENT SYSTEM'      )

student_grades={ }

def add_student(name,grade):
    student_grades[name]=grade
    print(f'Added {name} with a {grade}')

def update_student(name,grade):
    if name in student_grades:
        student_grades[name]=grade
        print('f{name} marks are updated to {grade}')
    else:
        print(f'student with name {name} is not found')

def del_student(name):
    if name in student_grades:
        del student_grades[name]
        print(f'record related to {name} is deleted')
    else:
        print('no student with name {name} is found')
def view_all_students():
    if student_grades:
        for name,grade in student_grades.items():
            print(f'{name}:{grade}')

    else:
        print(f'no data found')

def main():
    while True:
        print('ADD STUDENT','1')
        print('UPDATE STUDENT','2')
        print('DELETE STUDENT','3')
        print('VIEW STUDENT','4')
        print('exit,5')

        choice=int(input('Enter your choice'))
        if choice== 1:
            name=input('enter name you want to add on record')
            grade= int(input('enter grade of student you want to add in record'))
            add_student(name,grade)
            print('THE DESIRED RECORD HAS BEEN SUCCESSFULLY ADDED!!')
        elif choice==2:
            name=input('enter name ')
            grade=int(input('enter new grade'))
            update_student(name,grade)
            print('RECORD HAS BEEN SUCCESSFULLY UPDATED')
        elif choice==3:
            name=input('enter name of student of whom you want to delete the data')
            del_student(name)
            print('RECORD HAS BEEN SUCCESSFULLY DELETED')
        elif choice==4:
            view_all_students()
        elif choice==5:
            print('PROGRAM HAS BEEN CLOSED')
            break
        else:
            print('INVALID CHOICE!!!!')

main()
            
            
            
        
        
