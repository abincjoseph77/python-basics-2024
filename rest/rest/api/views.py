from django.shortcuts import render
from django.http import JsonResponse
from.models import Student
from .serializers import StudentSerializers
from rest_framework import status
from rest_framework.decorators import api_view
# Create your views here.

@api_view(['GET','POST'])
def index(request):
    if request.method == 'GET':
        students = Student.objects.all()
        serializers = StudentSerializers(students,many=True)
        return JsonResponse(serializers.data,safe=False)
    elif request.method == 'POST':
        serializers=StudentSerializers(data=request.data)
        if serializers.is_valid():
            serializers.save()
            return JsonResponse(serializers.data,status=status.HTTP_201_CREATED)
        return JsonResponse(serializers.data, status=status.HTTP_400_BAD_REQUEST)
    return JsonResponse()