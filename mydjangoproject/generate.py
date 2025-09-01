import os
from random import randint
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE","mydjangoproject.settings")
django.setup()

from FakerDBApp.models import Employees
from faker import Faker
fake=Faker()

def getemployeesdatas():
    f_empId = randint(100,999)
    f_empname = fake.name()
    f_empEmail =fake.email()
    f_empAge=randint(1,99)
    f_empsalary =randint(30000,60000)
    f_empAddress= fake.city()

