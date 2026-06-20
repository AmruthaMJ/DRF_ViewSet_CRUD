from django.shortcuts import render

# Create your views here.
from rest_framework.views import APIView
from rest_framework.viewsets import ViewSet
from app.models import *
from app.serializers import *
from rest_framework.response import Response




class ProductCrud(ViewSet):
    def list(self,request):
        PQS=Product.objects.all()
        PJD=ProductSerializers(PQS,many=True)
        return Response(PJD.data)


    def retrieve(self,request,pk):
        PQS=Product.objects.get(pk=pk)
        PJD=ProductSerializers(PQS)
        return Response(PJD.data)
    

    def create(self,request):
        SPO=ProductSerializers(data=request.data)
        if SPO.is_valid():
            SPO.save()
            return Response({'message':'Product is Added Successfullly'})
        else:
            return Response({'Failed':'Error Occured'})
        
    def update(self,request,pk):
        PO=Product.objects.get(pk=pk)
        SPO=ProductSerializers(PO,data=request.data)
        if SPO.is_valid():
            SPO.save()
            return Response({'message':'Product is Updated Successfullly'})
        else:
            return Response({'Failed':'Error Occured'})
        


    def partial_update(self,request,pk):
        PO=Product.objects.get(pk=pk)
        SPO=ProductSerializers(PO,data=request.data,partial=True)
        if SPO.is_valid():
            SPO.save()
            return Response({'message':'Product is Updated Successfullly'})
        else:
            return Response({'Failed':'Error Occured'})


    def destroy(self,request,pk):
        PO=Product.objects.get(pk=pk)
        PO.delete()
        return Response({'message':'Product Deleted Successfully'})
    
        