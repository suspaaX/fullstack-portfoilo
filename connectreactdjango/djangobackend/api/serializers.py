from rest_framework import serializers
from .views import Student

class StudentSerializer(serializers.ModelSerializer):
 class Meta:
  model = Student
  fields = ['id','stuname','email']