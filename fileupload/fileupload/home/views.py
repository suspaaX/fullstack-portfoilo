from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from serializers import*


# Create your views here.

class HandleFileUpload(APIView):

    def post(self,request):
        try:
            data = request.data

            serializer = Filelistserializers(data = data)

            if serializer.is.valid():
                serializer.save()
                return Response({
                    'status' :200 ,
                    'message' : 'files uploades sucessfully'
                })
