from django.db import models
import datetime

# Create your models here.

class Teacher(models.Model):
    teacher_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100, unique=True)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)

    # objects = models.Manager()

    def __str__(self):
        return f"{self.teacher_id} - {self.name}"


class Slot(models.Model):
    slot_id = models.AutoField(primary_key=True)
    slot_date = models.DateField(default=datetime.date.today)
    start_time = models.TimeField()
    end_time = models.TimeField()
    capacity = models.IntegerField()
    status = models.CharField(max_length=100, default='Pending')

    objects = models.Manager()

    def __str__(self):
        return f"Slot {self.slot_id} ({self.slot_date} {self.start_time}-{self.end_time})"
    
#  Teacher and Slot models should come first as Complaints model is using these as a Foreign key
class Complaints(models.Model):
    complain_id = models.AutoField(primary_key=True)
    complaint_name = models.CharField(max_length=100)
    contact = models.CharField(max_length=10)
    title = models.CharField(max_length=100)
    description = models.TextField()
    category = models.CharField(max_length=100)
    location = models.CharField(max_length=100)
    priority = models.CharField(max_length=100, default='Normal')
    status = models.CharField(max_length=100, default='Pending')
    submitted_at = models.DateTimeField(auto_now_add=True)

    assigned_slot = models.ForeignKey(Slot, on_delete=models.CASCADE, null=True, blank=True)
    teacher_id = models.ForeignKey(Teacher, on_delete=models.CASCADE, null=True, blank=True)

    objects = models.Manager()

    def __str__(self):
        return f"{self.complain_id} - {self.title}"
