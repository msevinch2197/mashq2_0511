class Student:
    def __init__(self, score):
        self.score = score

    @property
    def grade(self):
        if self.score >= 90:
            return "A"
        elif self.score >= 80:
            return "B"
        elif self.score >= 70:
            return "C"
        elif self.score >= 60:
            return "D"
        else:
            return "F"

    @grade.setter
    def grade(self, letter):
        grades = {"A": 95, "B": 85, "C": 75, "D": 65, "F": 50}
        if letter in grades:
            self.score = grades[letter]
        else:
            raise ValueError("Noto‘g‘ri baho harfi!")

    def __str__(self):
        return f"Talaba bahosi: {self.score}, harf bahosi: {self.grade}"


student = Student(88)
print(student)

student.grade = "A"
print(student)

student.grade = "F"
print(student)
