from rest_framework.response import Response
from rest_framework import status
from medicare_app.models import Patient,ServedQueue,ServingQueue,Bill
from medicare_app.serializers import Patient_Serializer,Served_Queue_Serializer,Serving_Queue_Serializer,Bill_Serializer
from medicare_app.logic import calculate_priority_score,add_patient_to_queue,remove_patient_from_queue,served_patient,billing
from rest_framework.views import APIView
# Create your views here.

class Add_Patient_View(APIView):
    def post(self,request):
        serializer=Patient_Serializer(data=request.data)
        if serializer.is_valid():
            newpatient=serializer.save()
            add_patient_to_queue(newpatient)
            return Response({"message":"Patient added successfully"},status=status.HTTP_201_CREATED)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)

class Waiting_Queue_View(APIView):
    def get(self,request):
        queue=ServingQueue.objects.filter(current_status='Waiting').order_by('-score','join_time')
        serializer=Serving_Queue_Serializer(queue,many=True)
        return Response(serializer.data,status=status.HTTP_200_OK)
    
class Remove_From_Queue_View(APIView):
    def post(self,request,pk):
        try:

            queue_entry=ServingQueue.objects.get(pk=pk)
        except ServingQueue.DoesNotExist:
            return Response({"error":"Queue does not exist"},status=status.HTTP_404_NOT_FOUND)
     
        reason=request.data.get('reason')
        if not reason:
            return Response({"error":"Reason is required"},status=status.HTTP_400_BAD_REQUEST)
        
        try:
            remove_patient_from_queue(queue_entry,reason)
            return Response({"message":f"Patient has been removed or updated from queue with reason {reason}"})
        except ValueError as e:
            return Response({"error":str(e)},status=status.HTTP_400_BAD_REQUEST)

class Served_Patient_View(APIView):
    def post(self,request,pk):
        try:
            queue_entry=ServingQueue.objects.get(pk=pk)
        except ServingQueue.DoesNotExist:
            return Response({"error":"Entry does not exist"},status=status.HTTP_404_NOT_FOUND)
        
        servedQ_obj=served_patient(queue_entry)
        serializer=Served_Queue_Serializer(servedQ_obj)
        return Response(serializer.data,status=status.HTTP_201_CREATED)
    
class Served_Patient_List_View(APIView):
    def get(self,request):
        servedobj=ServedQueue.objects.all()
        serializer=Served_Queue_Serializer(servedobj,many=True)
        return Response(serializer.data)

class Create_Bill_View(APIView):
    def post(self,request,pk):
        try:
            served_entry=ServedQueue.objects.get(pk=pk)
        except ServedQueue.DoesNotExist:
            return Response({"error":"Entry does not exist"},status=status.HTTP_404_NOT_FOUND)
        
        cons_fee=request.data.get('consultation_fee',0)
        ext_charges=request.data.get('extra_charges',0)
        curr_status=request.data.get('status','Unpaid')

        bill_obj=billing(served_entry,cons_fee,ext_charges,curr_status)
        serializer=Bill_Serializer(bill_obj)
        return Response(serializer.data,status=status.HTTP_201_CREATED)

class List_Bill_View(APIView):
    def get(self,request):
        bill_obj=Bill.objects.all().order_by('-created_at')
        serializer=Bill_Serializer(bill_obj,many=True)
        return Response(serializer.data)
