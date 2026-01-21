from django.db import models
from django.contrib.auth.models import User



class CourseRequest(models.Model):
    STATUS_CHOICES=[
        ("PENDING","Pending"),
        ("PROCTOR_APPROVED","Proctor Approved"),
        ("HOD_APPROVED", "HOD Approved"),
        ("COE_APPROVED", "COE Approved"),
        ("REJECTED", "Rejected"),
    ]

    student=models.ForeignKey(User,on_delete=models.CASCADE)
    course_name=models.CharField(max_length=200)
    status=models.CharField(max_length=20,choices=STATUS_CHOICES,default="Pending")
    created_at=models.DateTimeField(auto_now_add=True)

    def ___str__(self):
        return f"{self.student.username} - {self.course_name} - ({self.status})"