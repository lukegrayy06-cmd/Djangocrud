from django.db import models

class Student(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    grade = models.CharField(max_length=10) 
    course = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.name} is studying {self.course} and has grade {self.grade} and this is their age {self.age}"
