'''

'''
from django.contrib import admin
from base.models import Emp,Activates
# from base.models import Student

# Register your models here.
class EmpAdmin(admin.ModelAdmin):
    list_display=['Ename','Esal','Edes','Edoj','Eph']
    list_display_links=['Edes','Ename']

class ActivatesAdmin(admin.ModelAdmin):
    list_display=['Task','is_completed']

admin.site.register(Emp,EmpAdmin)
admin.site.register(Activates,ActivatesAdmin)
# admin.site.register(Student)

    

