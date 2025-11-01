from django.http import JsonResponse
import logging
import os
from rest_framework.views import APIView
from rest_framework.response import Response
from drf_yasg.utils import swagger_auto_schema

class Users(APIView):
    @swagger_auto_schema(operation_id="Get Users")  # Custom operationId
    def get(self, request):  # Correct method signature with 'self'
        print("Inside the Users view")
        return Response({"status": "OK"})
        
    def getdata(self,request):
        print("inside another function")
        return Response({"status2": "OK"})