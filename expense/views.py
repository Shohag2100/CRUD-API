from django.shortcuts import render
from rest_framework.response import Response
from .models import Transection  # Ensure this is the correct model
from .serializers import TransectionSerializer  # Ensure this is the correct serializer
from rest_framework.decorators import api_view
from rest_framework.views import APIView

# Renamed the function to avoid conflict with the model name
@api_view(['GET', 'POST'])
def get_transactions(request):  # Renamed function to avoid conflict
    queryset = Transection.objects.all()  # Query the Transection model
    serializer = TransectionSerializer(queryset, many=True)  # Serialize the queryset

    return Response({
        "data": serializer.data  # Return the serialized data in the response
    })


class TransactionAPIView(APIView):
    def get(self, request):
        queryset = Transection.objects.all()
        serializer = TransectionSerializer(queryset, many=True)
        return Response({
        "data": serializer.data 

        })
    
    def post(self, request):
        return Response({
            "message": "This is a POST request for transactions"
        })
    
    def put(self, request):
        return Response({
            "message": "This is a PUT request for transactions"
        })
    
    def delete(self, request):
        return Response({
            "message": "This is a DELETE request for transactions"
        })
    
    def patch(self, request):
        return Response({
            "message": "This is a PATCH request for transactions"
        })