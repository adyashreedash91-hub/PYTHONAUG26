
from rest_framework.decorators import api_view, authentication_classes, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from .models import Employee


# GET
@api_view(['GET'])
def get_employee(request):
    employees = Employee.objects.all()

    data = []
    for emp in employees:
        data.append({
            'id': emp.id,
            'name': emp.name,
            'age': emp.age,
            'salary': emp.salary,
            'city': emp.city,
            'gender': emp.gender
        })

    return Response(data)


# POST
@api_view(['POST'])
def create_employee(request):
    employee = Employee.objects.create(
        name=request.data.get('name'),
        age=request.data.get('age'),
        salary=request.data.get('salary'),
        city=request.data.get('city'),
        gender=request.data.get('gender')
    )

    return Response({
        'message': 'Employee created successfully',
        'id': employee.id
    })

@api_view(['PUT'])
@authentication_classes([])
@permission_classes([AllowAny])
def edit_employee(request, id):
    try:
        employee = Employee.objects.get(id=id)

        employee.name = request.data.get('name', employee.name)
        employee.age = request.data.get('age', employee.age)
        employee.salary = request.data.get('salary', employee.salary)
        employee.city = request.data.get('city', employee.city)
        employee.gender = request.data.get('gender', employee.gender)

        employee.save()

        return Response({
            'message': 'Employee updated successfully'
        })

    except Employee.DoesNotExist:
        return Response({
            'message': 'Employee not found'
        }, )


    
@api_view(['DELETE'])
def delete_employee(request, id):
    try:
        employee = Employee.objects.get(id=id)
        employee.delete()

        return Response({
            'message': 'Employee deleted successfully'
        })

    except Employee.DoesNotExist:
        return Response({
            'message': 'Employee not found'
        }, )
