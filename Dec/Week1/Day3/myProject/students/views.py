from django.shortcuts import render
from  rest_framework.decorators import api_view
from rest_framework.response import Response

# Create your views here.
api_view(['POST'])
def create_student(request):
    # return Response("Lets add students")
    ser_res=Studentserializer(data = request.data)

    if ser_res.is_valid():
        ser_res.save()
        return Response(ser_res.data)
    
    return Response(ser_res.error)


@api_view(['GET'])
def get_students(request):
    
    return Response("Lets get student")
    
    


    # return Response(request.data)