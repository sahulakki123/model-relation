from django.shortcuts import render
from .models import *

# Create your views here.
def home(req):
    stu_data = Student.objects.all()
    print(stu_data)
    for i in stu_data:
        print(i.name ,i.mobile ,i.father_name ,i.email ,i.course ,i.student.roll_no ,i.student.allotted_date)

    uni_data = UniversityRoll.objects.all() 

    for i in uni_data:
        print(i.student.name ,i.student.mobile ,i.student.father_name ,i.student.email ,i.student.course ,i.roll_no ,i.allotted_date)
    return render(req ,'show.html' ,{'data1':stu_data ,'data2':uni_data})