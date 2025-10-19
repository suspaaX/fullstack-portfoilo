from django.shortcuts import render
from api.models import Profile
from api.serializers import Profileserializers
from rest_framework.views import APIView
from rest_framework import status

class ProfileView(APIView):
    def post (self,request,format=None):
        serializer = Profileserializers(data = request.data)
        if serializer.is_valid():
            serializer.save()
            return Response ({'msg':'Resume Uploaded Sucessfully','status':'sucesss','candidate':serializer.data},
            status= status.HTTP_201_CREATED)
        return Resonse(serializer.errors)
    
    def get(self,request,format=None):
        candidate = Profile.objects.all()
        serializers = Profileserializers(candidate,many=True)
        return Response({'status':'sucess','candidate':'serializer.data'},
            status=status.HTTP_200_OK)