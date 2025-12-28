'''
python manage.py makemigrations ------------------------------------>(use to convert pythn code into sql query)
python manage.py sqlmigarte appname(here base) filename(here 0001) ---------->(use to display the python code into sql query)
python manage.py migrate----------------------------------------------------->(use to apply all sql query on db)
admin.site.register(Activates)------>do regesiter in admin.py
'''
#to do CRUD operations
#1) create tables
'''
step 1: python manage.py shell------------------------------>(use to open the shell to do CRUD operation)
step 2: from appname.models import cname--------------------------------->  from base.models import Emp 
step 3: obj=cname(col_name=value,col2_name= value....coln_name= value)-------->  e1=Emp(Ename='rosh'...)
step 4: obj.save()-------------------------------------------------------------->  e1.save()
'''
#or
'''
step 1: python manage.py shell------------------------------>(use to open the shell to do CRUD operation)
step 2: from appname.models import cname--------------------> from base.models import Emp 
step 3: cname.objects.create(col_name=value,col2_name= value.....coln_name= value)---> Emp.objects.create
step 4: no need to save
'''
#2) read the table form db 
# using all() used to get all the recods
'''
step 1: python manage.py shell------------------------------->(use to open the shell to do CRUD operation)
step 2: from appname.models import cname---------------------> from base.models import Emp 
step 3: var=cname.objects.all()------------------------------> data=Emp.objects.all()
step 4: var[0].ename------------------------------------> data[0].Ename  (get the 1st row ename data(rosh)

bonus: var[0].__dict__---------------------------> data[0].__dict__ (use to get all the data from 0 index)
bouns:  for i in data:
            print(i.Ename)------------------------------>   roshh
                                                            roshan
                                                            rosan
                                                            kavi
                                                            dharun
                                                            senthil
                                                            santhosh
'''
#using get() used to get only one recods
'''
step 1: python manage.py shell------------------------------->(use to open the shell to do CRUD operation)
step 2: from appname.models import cname---------------------> from base.models import Emp 
step 3: var=cname.objects.get(field_name=values)---> data=Emp.objects.get(Ename='roshan')
step 4: var.Ename------------------->data.Esal
'''
#using filter() used to get the multiple recoads
'''
step 1: python manage.py shell------------------------------->(use to open the shell to do CRUD operation)
step 2: from appname.models import cname---------------------> from base.models import Emp 
step 3: var=cname.objects.filter(field_name=values)------>data=Emp.objects.filter(Ename='roshan')
step 4: 
'''
#3)update
'''
step 1: python manage.py shell------------------------------->(use to open the shell to do CRUD operation)
step 2: from appname.models import cname---------------------> from base.models import Emp 
step 3: var=cname.objects.get(field_name=values)---> data=Emp.objects.get(Ename='roshan')
step 4: var.Esal=34567------------------------------>data.Edes='unemployee'
step 5:var.save()------------------------------------>data.save()
'''
#4)delete
'''
step 1: python manage.py shell------------------------------->(use to open the shell to do CRUD operation)
step 2: from appname.models import cname---------------------> from base.models import Emp 
step 3: var=cname.objects.get(field_name=values)---> data=Emp.objects.get(Ename='roshan')
step 4:var.delete()--------------------------------> data.save()
'''
#
'''
Esal < 30000  ==> Emp.objects.filter(Esal__lt=30000)
Esal > 30000  ==> Emp.objects.filter(Esal__gt=30000)
Esal >=30000  ==> Emp.objects.filter(Esal__gte=30000)
Esal <= 30000 ==> Emp.objects.filter(Esal__lte=30000)
              ==> Emp.objects.filter(Ename__startswith='k')
              ==> Emp.objects.filter(Ename__endswith='k') 
              ==> Emp.objects.filter(Ename__contains='dev') 
'''
#combine two conditions
'''
Emp.objects.filter(Edes='dev') and Emp.objects.filter(Esal=70000)
'''
#combine more than two conditions
'''
from django.db.models import Q
Emp.objects.filter( Q(Edes='dev') | Q(Esal=20000) )
Emp.objects.filter( Q(Edes='dev') | Q(Edes='ui') & Q(Esal__gte=20000) )
'''


from django.db import models



# Create your models here.
class Emp(models.Model):
    Ename=models.CharField()
    Esal=models.FloatField(default=0)
    Edes=models.CharField()
    Eage=models.IntegerField()
    Edoj=models.DateField()
    Eph=models.IntegerField()
  
    

class Student(models.Model):
    Sname=models.CharField()
    Sgrade=models.CharField()
    Sage=models.IntegerField(default=0)
    Sdob=models.DateField()
    Sph=models.IntegerField()
    
class Activates(models.Model):
    Task=models.CharField(max_length=100)
    is_completed=models.BooleanField(default=False)
    created_at=models.DateField(auto_now_add=True)
    updated_at=models.DateField(auto_now=True)

    def __str__(self):
        return self.Task




# class qstudent(models.Model):
#     Sbatch=models.CharField()
#     Sdate=models.CharField()
#     Sname=models.IntegerField(default=0)
#     Sphno=models.DateField()
#     Sdegree=models.IntegerField()
#     Sstream=models.CharField()
#     S10th=models.CharField()
#     Sname=models.IntegerField(default=0)
#     Sphno=models.DateField()
#     Sdegree=models.IntegerField()


    

    