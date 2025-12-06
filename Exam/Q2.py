class Student:

    def __init__(self, name,marks):
        self.name = name
        self.marks = marks

    def get_average(self):
        if not self.marks:
            return 0
        return sum(self.marks) / len(self.marks)
    
    def grade(self):
        avg = self.get_average()
        if avg >= 90:
            return 'A' 
        elif avg >= 75:
            return 'B'
        elif avg >= 50:
            return 'C'
        else:
            return 'Fail'
        
s1 = Student("Smit", [80, 70, 68])
print('Your Name is :',s1.name)
print('Your Average marks : ',s1.get_average())
print('You Got Grade : ',s1.grade())

s2 = Student("Vishal", [80,98,88])
print('Your Name is :',s2.name)
print('Your Average marks : ',s2.get_average())
print('You Got Grade : ',s2.grade())

s3 = Student("Grijesh", [78,88,48])
print('Your Name is :',s3.name)
print('Your Average marks : ',s3.get_average())
print('You Got Grade : ',s3.grade())
