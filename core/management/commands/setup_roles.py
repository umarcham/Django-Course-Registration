from django.core.management.base import BaseCommand
from django.contrib.auth.models import Group,Permission
from django.contrib.contenttypes.models import ContentType
from core.models import CourseRequest

class Command(BaseCommand):
    help="Create groups and assign permissions"

    def handle(self, *args, **kwargs):
        content_type=ContentType.objects.get_for_model(CourseRequest)
        perms={
            "add":Permission.objects.get(codename="add_courserequest",content_type=content_type),
            "view":Permission.objects.get(codename="view_courserequest",content_type=content_type),
            "change":Permission.objects.get(codename="change_courserequest",content_type=content_type),
            "delete":Permission.objects.get(codename="delete_courserequest",content_type=content_type),
        }
        roles={
            "student":[perms["add"],perms["view"]],
            "proctor":[perms["view"],perms["change"]],
            "hod":[perms["view"],perms["change"]],
            "coe":[perms["view"],perms["change"],perms["delete"]],
        }
        for role,permissions in roles.items():
            group,created=Group.objects.get_or_create(name=role)
            group.permissions.set(permissions)
            group.save()
            self.stdout.write(self.style.SUCCESS(f"✅ Group '{role}' configured"))
        
        self.stdout.write(self.style.SUCCESS("🎉 Roles & permissions setup completed!"))

