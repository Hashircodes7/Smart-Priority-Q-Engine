from rest_framework import serializers
from medicare_app.models import Patient, ServingQueue, ServedQueue, Bill

class Patient_Serializer(serializers.ModelSerializer):
    class Meta:
        model=Patient
        fields='__all__'


class Serving_Queue_Serializer(serializers.ModelSerializer):
    patient=Patient_Serializer(read_only=True)
    class Meta:
        model=ServingQueue
        fields='__all__'
        

class Served_Queue_Serializer(serializers.ModelSerializer):
    patient=Patient_Serializer(read_only=True)
    class Meta:
        model=ServedQueue
        fields='__all__'


class Bill_Serializer(serializers.ModelSerializer):
    patient=Served_Queue_Serializer(read_only=True)
    class Meta:
        model=Bill
        fields='__all__'