from django.db import models
import datetime

# Create your models here.

class Teacher(models.Model):
    teacher_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return (self.teacher_id)


class Slot(models.Model):
    slot_id = models.AutoField(primary_key=True)
    slot_date = models.DateField(default=datetime.date.today)
    start_time = models.TimeField()
    end_time = models.TimeField()
    capacity = models.IntegerField()
    status = models.CharField(max_length=100, default='Pending')

    def __str__(self):
        return (self.slot_id)



class Slot(models.Model):
    slot_id = models.AutoField(primary_key=True)
    slot_date = models.DateField(default=datetime.date.today)
    start_time = models.TimeField()
    end_time = models.TimeField()
    capacity = models.IntegerField()
    status = models.CharField(max_length=100,default='Pending')

    def __str__(self):
        return self.slot_id
    
#  Teacher and Slot models should come first as Complaints model is using these as a Foreign key
class Complaints(models.Model):
    complain_id = models.AutoField(primary_key=True)
    complaint_name = models.CharField(max_length=100)
    contact = models.CharField(max_length=10)
    title = models.CharField(max_length=100)
    description = models.TextField()
    category = models.CharField(max_length=100)
    location = models.CharField(max_length=100)
    priority = models.CharField(max_length=100)
    status = models.CharField(max_length=100, default='Pending')
    submitted_at = models.DateTimeField(auto_now_add=True)

<<<<<<< HEAD
    assigned_slot = models.ForeignKey(Slot, on_delete=models.CASCADE)
    teacher_id = models.ForeignKey(Teacher, on_delete=models.CASCADE)

    def __str__(self):
        return (self.complain_id)
=======
    assigned_slot = models.ForeignKey(Slot,on_delete=models.CASCADE)
    teacher_id = models.ForeignKey(Teacher,on_delete=models.CASCADE)

    def __str__(self):
        return self.complain_id


>>>>>>> 9b85b4ea14e547d1e9ab0d599cd1b20e9a700cc2
