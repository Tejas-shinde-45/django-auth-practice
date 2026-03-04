from django.shortcuts import render

# # Create your views here.

# sesssion based user authentications......

# from django.shortcuts import render, redirect
# from django.contrib.auth import authenticate, login, logout
# from django.contrib.auth.models import User
# from django.contrib import messages
# from django.http import HttpResponse

# def register(request):
#     if request.method == 'POST':
#         username = request.POST['username']
#         password = request.POST['password']
#         if User.objects.filter(username=username).exists():
#             messages.error(request, 'Username already exists')
#             return redirect('register')
#         user = User.objects.create_user(username=username, password=password)
#         user.save()
#         messages.success(request, 'Registration successful. Please log in.')
#         return redirect('login')
#     return render(request, 'authapp/register.html')


# def login_view(request):
#     if request.method == 'POST':
#         username = request.POST['username']
#         password = request.POST['password']
#         user = authenticate(request, username=username, password=password)
#         if user is not None:
#             login(request, user)
#             return redirect('home')
#         else:
#             messages.error(request, 'Invalid username or password')
#             return redirect('login')
#     return render(request, 'authapp/login.html')

# def logout_view(request):
#     logout(request)
#     return redirect('login')

# def home(request):
#     if not request.user.is_authenticated:
#         return redirect('login')
#     messages.success(request,'you have successfully logged in....')
#     return render(request, 'authapp/home.html')


# jwt based authentications

# from rest_framework.decorators import api_view
# from rest_framework.response import Response
# from rest_framework.permissions import IsAuthenticated

# @api_view(['GET'])
# def protected_view(request):
#     return Response({"message": "You are authenticated"})


from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Employee
from .serializers import EmployeeSerializer

@api_view(['GET','POST','DELETE'])
def employee_listt(request):

    if request.method =='GET':
        employee=Employee.objects.all()
        serializer=EmployeeSerializer(employee,many=True)
        return Response(serializer.data)
    elif request.method =='POST':
        serializer=EmployeeSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=status.HTTP_201_CREATED)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
@api_view(['Delete','PUT'])
def employee_list(request,pk):
    if request.method == 'Delete':
        employee=Employee.objects.get(pk=pk)
        employee.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
    
    if request.method=='PUT':
        employee=Employee.objects.get(pk=pk)
        serializer=EmployeeSerializer(employee,data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors)





