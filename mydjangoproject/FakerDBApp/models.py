from django.db import models


class Employees(models.Model):
    employee_id=models.IntegerField()
    employee_name=models.CharField(max_length=12)
    employee_email=models.EmailField()
    employee_Age=models.IntegerField()
    employee_address=models.CharField(max_length=25)

    def __str__(self):
        return self.employee_name
