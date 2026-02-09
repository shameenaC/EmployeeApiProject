from django.shortcuts import render
from rest_framework import viewsets
from employee.models import Employee
from employee.serializers import EmployeeSerializer
from employee.serializers import UserSerializer
from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

# Create your views here.
class EmployeeView(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticated]
    queryset=Employee.objects.all()
    serializer_class=EmployeeSerializer
from django.contrib.auth.models import User
class UserView(viewsets.ModelViewSet):
    queryset=User.objects.all()
    serializer_class = UserSerializer

class LogoutView(APIView):
    def get(self,request):
        self.request.user.auth_token.delete()
        return Response({'message':'logout successfully'},status=status.HTTP_200_OK)