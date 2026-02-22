
import sys
from student_system.manager import StudentManager

def print_menu():
    print("\n--- სტუდენტების მართვის სისტემა ---")
    print("1. ახალი სტუდენტის დამატება")
    print("2. ყველა სტუდენტის ნახვა")
    print("3. სტუდენტის ძებნა ნომრის მიხედვით")
    print("4. შეფასების განახლება")
    print("5. სტუდენტის წაშლა")
    print("6. გასვლა")
    print("-" * 35)

def main():
    manager = StudentManager()

    while True:
        print_menu()
        choice = input("შეიყვანეთ ნომერი (1-6): ")

        if choice == '1':
            print("\nახალი სტუდენტის დამატება")
            name = input("სახელი: ").strip()
            if not name:
                print("სახელი არ შეიძლება ცარიელი იყოს.")
                continue

            while True:
                try:
                    roll_number = int(input("სიის ნომერი: "))
                    if roll_number <= 0:
                        print("ნომერი უნდა იყოს დადებითი.")
                        continue
                    break
                except ValueError:
                    print("გთხოვთ შეიყვანოთ რიცხვი.")

            while True:
                grade = input("შეფასება (A, B, C...): ").strip().upper()
                if len(grade) == 1 and grade.isalpha():
                    break
                print("გთხოვთ შეიყვანოთ ერთი ასო.")

            manager.add_student(name, roll_number, grade)

        elif choice == '2':
            students = manager.get_all_students()
            if not students:
                print("სია ცარიელია.")
            else:
                print()
                for s in students:
                    print(s.get_details())

        elif choice == '3':
            try:
                roll = int(input("სიის ნომერი: "))
                student = manager.find_student_by_roll(roll)
                if student:
                    print(student.get_details())
                else:
                    print(f"სტუდენტი ნომრით {roll} ვერ მოიძებნა.")
            except ValueError:
                print("არასწორი ნომერი.")

        elif choice == '4':
            try:
                roll = int(input("სტუდენტის სიის ნომერი: "))
                new_grade = input("ახალი შეფასება: ").strip().upper()
                if len(new_grade) == 1 and new_grade.isalpha():
                    manager.update_student_grade(roll, new_grade)
                else:
                    print("არასწორი შეფასება.")
            except ValueError:
                print("არასწორი ნომერი.")

        elif choice == '5':
            try:
                roll = int(input("სტუდენტის ნომერი: "))
                confirm = input("დაადასტურეთ წაშლა (y/n)? ").lower()
                if confirm == 'y':
                    manager.delete_student(roll)
                else:
                    print("წაშლა გაუქმებულია.")
            except ValueError:
                print("არასწორი ნომერი.")

        elif choice == '6':
            print("მშვიდობით!")
            sys.exit()

        else:
            print("არასწორი არჩევანი.")

if __name__ == "__main__":
    main()
