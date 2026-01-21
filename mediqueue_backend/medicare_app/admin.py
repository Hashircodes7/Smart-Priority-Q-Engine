from django.contrib import admin
from medicare_app.models import Patient,ServedQueue,ServingQueue,Bill
# Register your models here.
@admin.register(Patient)
class Patient_Register(admin.ModelAdmin):
    list_display=['id','name','age','patient_type','app_time']
    search_fields=['name','age','patient_type']

@admin.register(ServingQueue)
class Serving_Queue_Register(admin.ModelAdmin):
    list_display=['id','score','join_time','position','current_status']
    search_fields=['patient__name','score','join_time','position']


@admin.register(ServedQueue)
class Served_Queue_Register(admin.ModelAdmin):
    list_display=['id','served_duration','served_time']
    search_fields=['patient__name','served_duration','served_time']


@admin.register(Bill)
class Bill_Register(admin.ModelAdmin):
    list_display=['id','consultation_fee','extra_charges','status','created_at']
    search_fields=['patient__patient__name','status']

