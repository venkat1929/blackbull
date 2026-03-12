from django.db import models

class Member(models.Model):
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    email = models.EmailField()
    start_date = models.DateField()
    end_date = models.DateField()

    def __str__(self):
        return self.name


class Attendance(models.Model):
    member = models.ForeignKey(Member, on_delete=models.CASCADE)
    date = models.DateField(auto_now_add=True)
    status = models.CharField(max_length=10, default="Present")

    def __str__(self):
        return self.member.name