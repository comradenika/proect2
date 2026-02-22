
class Person:
    def __init__(self, name):
        self._name = name

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        if not value or len(value.strip()) == 0:
            raise ValueError("სახელი არ შეიძლება იყოს ცარიელი.")
        self._name = value

    def get_details(self):
        return f"სახელი: {self._name}"


class Student(Person):
    def __init__(self, name, roll_number, grade):
        super().__init__(name)
        self._roll_number = int(roll_number)
        self._grade = grade

    @property
    def roll_number(self):
        return self._roll_number

    @property
    def grade(self):
        return self._grade

    @grade.setter
    def grade(self, value):
        if len(str(value)) != 1 or not str(value).isalpha():
            raise ValueError("შეფასება უნდა იყოს ერთი ასო.")
        self._grade = str(value).upper()

    def get_details(self):
        return f"სტუდენტი: {self.name} | სიის N: {self.roll_number} | შეფასება: {self.grade}"

    def to_dict(self):
        return {
            "name": self.name,
            "roll_number": self.roll_number,
            "grade": self.grade
        }

    @classmethod
    def from_dict(cls, data):
        return cls(data["name"], data["roll_number"], data["grade"])
