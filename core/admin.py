from typing import Any
from django.contrib import admin
from django.http import HttpRequest
from .models import CourseRequest


@admin.register(CourseRequest)
class CourseRequestAdmin(admin.ModelAdmin):
    def get_fields(self,request,obj=None):
        if request.user.groups.filter(name="student").exists():
            return ("course_name","status")
        return ("student", "course_name", "status")
    
    def get_readonly_fields(self, request, obj=None):
        if request.user.groups.filter(name="student").exists():
            return("status",)
        return ()
    
    def save_model(self,request,obj,form,change):
        if request.user.groups.filter(name="student").exists():
            obj.student=request.user
            if not change:
                obj.status="PENDING"
        super().save_model(request, obj, form, change)
    
    def has_change_permission(self, request, obj=None):
        
        return True
    
    

