
import os
import json
from .models import Student

class StudentManager:

    def __init__(self, filename="students_data.json"):
        self.filename = os.path.abspath(filename)
        self.students = []
        self.load_data()

    def load_data(self):
        if os.path.exists(self.filename):
            try:
                with open(self.filename, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    self.students = [Student.from_dict(item) for item in data]
                print("მონაცემები ჩაიტვირთა.")
            except (json.JSONDecodeError, KeyError):
                print("ფაილის წაკითხვისას შეცდომა.")
                self.students = []
        else:
            self.students = []

    def save_data(self):
        try:
            data = [s.to_dict() for s in self.students]
            with open(self.filename, 'w', encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent=4)
        except IOError as e:
            print(f"შენახვის შეცდომა: {e}")

    def add_student(self, name, roll_number, grade):
        if self.find_student_by_roll(roll_number):
            print(f"სტუდენტი ნომრით {roll_number} უკვე არსებობს.")
            return
        try:
            st = Student(name, roll_number, grade)
            self.students.append(st)
            self.save_data()
            print(f"სტუდენტი {name} დაემატა.")
        except Exception as e:
            print(f"შეცდომა: {e}")

    def get_all_students(self):
        return self.students

    def find_student_by_roll(self, roll_number):
        for s in self.students:
            if s.roll_number == roll_number:
                return s
        return None

    def update_student_grade(self, roll_number, new_grade):
        st = self.find_student_by_roll(roll_number)
        if st:
            try:
                old = st.grade
                st.grade = new_grade
                self.save_data()
                print(f"შეფასება შეიცვალა: {old} -> {new_grade}")
            except ValueError as e:
                print(f"შეცდომა: {e}")
        else:
            print(f"სტუდენტი ნომრით {roll_number} ვერ მოიძებნა.")

    def delete_student(self, roll_number):
        st = self.find_student_by_roll(roll_number)
        if st:
            self.students.remove(st)
            self.save_data()
            print(f"სტუდენტი ნომრით {roll_number} წაიშალა.")
        else:
            print(f"სტუდენტი ნომრით {roll_number} ვერ მოიძებნა.")
