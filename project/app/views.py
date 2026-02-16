from django.shortcuts import render
from .models import *
# Create your views here.

def forword(request):
    stu_data=Student1.objects.get(id=2)
    print(stu_data.name)
    print(stu_data.email)
    print(stu_data.contact)
    print(stu_data.d_name)
    print(stu_data.d_name.d_name)



# def reverse(request):
#     dep_data=Department.objects.get(id=1)
#     print(dep_data.d_name)
#     print(dep_data.aman)
#     print(dep_data.aman.name)
#     print(dep_data.aman.email)
#     print(dep_data.aman.contact)

def reverse(request):
    dep=Department.objects.get(d_name='It')
    all_stu=dep.aman.all()
    print(all_stu)

    for i in all_stu:
        print(i)


# many to many yeh terminal par chalana hai forword access ke liye 
# v_object=Vehical.objects.get(id=1)
# x=v_object.fuel_name.all()
# x
# for i in x:
#      i 

# reverse access terminal 

# fuel_object=Fuel.objects.get(name='perol')
# x=fuel_object.vehical.all()
# x
# for i in x:
#     i