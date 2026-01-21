from django.db import models

# Create your models here.
class Patient(models.Model):
    name=models.CharField(max_length=30,null=False,blank=False)
    age=models.IntegerField(null=False,blank=False)
    type_choices=[('Appointment','appointment'),('Emergency','emergency'),('Normal','normal'),('Senior','senior')]
    patient_type=models.CharField(max_length=15,choices=type_choices,default='Normal',null=False,blank=False)
    app_time=models.DateTimeField(null=True,blank=True)


class ServingQueue(models.Model):
    patient=models.ForeignKey(Patient,related_name='servingqueues',on_delete=models.CASCADE)
    score=models.IntegerField(null=False,blank=False)
    join_time=models.DateTimeField(auto_now_add=True,null=False,blank=False)
    position=models.IntegerField(null=False,blank=False)
    status_choices=[('Waiting','waiting'),('Serving','serving'),('Served','served'),('Left','left'),('Cancelled','cancelled'),('Timeout','timeout')]
    current_status=models.CharField(max_length=15,choices=status_choices,null=False,blank=False,default='Waiting')

    def __str__(self):
        return self.patient.name

class ServedQueue(models.Model):
    patient=models.ForeignKey(Patient,related_name='servedqueues',on_delete=models.CASCADE)
    served_duration=models.TimeField(null=False,blank=False)
    served_time=models.DateTimeField(auto_now_add=True,null=False,blank=False)

    def __str__(self):
        return self.patient.name


class Bill(models.Model):
    patient=models.ForeignKey(ServedQueue,on_delete=models.CASCADE)
    consultation_fee=models.IntegerField(null=False,blank=False)
    extra_charges=models.IntegerField()
    status_choices=[('Unpaid','unpaid'),('Paid','paid')]
    status=models.CharField(max_length=15,choices=status_choices,default='Unpaid')
    created_at=models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.patient.patient.name

