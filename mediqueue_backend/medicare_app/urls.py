from django.contrib import admin
from django.urls import path
from .views import Add_Patient_View,Waiting_Queue_View,Remove_From_Queue_View,Served_Patient_View,Create_Bill_View,List_Bill_View,Served_Patient_List_View
urlpatterns = [
    
    path('addpatient/',Add_Patient_View.as_view(),name='addpatient'),
    path('waitinglist/',Waiting_Queue_View.as_view(),name='waitinglist'),
    path('removepatient/<int:pk>/',Remove_From_Queue_View.as_view(),name='removepatient'),
    path('servedpatient/<int:pk>/',Served_Patient_View.as_view(),name='servedpatient'),
    path('servedlist/',Served_Patient_List_View.as_view(),name='servedlist'),
    path('createbill/<int:pk>/',Create_Bill_View.as_view(),name='createbill'),
    path('viewbills/',List_Bill_View.as_view(),name='listbill')
]