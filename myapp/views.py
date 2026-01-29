from django.shortcuts import render
from myapp.models import Employee
from django.http import HttpResponse
from django.views.generic import View
import json

# Create your views here.
class EmployeeDetials(View):
    def get(self,request,id,*args, **kwargs): 
        emp = Employee.objects.get(id=id)
        emp_data = {
            'name':emp.name,
            'age':emp.age,
            'email':emp.email,
            'place':emp.place,
            'job':emp.job,
            'sal':emp.sal
        }
        json_data = json.dumps(emp_data)
        return HttpResponse(json_data,content_type = 'application/json')