from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.

class User(AbstractUser):
    user_type = models.CharField(max_length=30)
    class Meta:
        db_table = 'USER'

class Department(models.Model):
    department_name = models.CharField(max_length=60)
    class Meta:
        db_table = 'DEPARTMENT'

class Students(models.Model):
    department_id = models.ForeignKey(Department,on_delete=models.CASCADE)
    stud_id = models.ForeignKey(User,on_delete=models.CASCADE)
    age = models.IntegerField()
    phone = models.BigIntegerField()
    qualification = models.CharField(max_length=100, null=True, blank=True)
    class Meta:
        db_table = 'STUDENTS'

class Teachers(models.Model):
    department_id = models.ForeignKey(Department,on_delete=models.CASCADE)
    teacher_id = models.ForeignKey(User,on_delete=models.CASCADE)
    age = models.IntegerField()
    phone = models.BigIntegerField()
    qualification = models.CharField(max_length=100, null=True, blank=True)
    class Meta:
        db_table = 'TEACHERS'