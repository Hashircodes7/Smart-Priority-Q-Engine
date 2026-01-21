from medicare_app.models import ServedQueue,ServingQueue,Bill
from django.db import transaction
from django.db.models import F
import datetime
def calculate_priority_score(patient):
    agepts=0
    if(patient.age >= 0 and patient.age <20):
        agepts=10
    elif(patient.age>=20 and patient.age <40):
        agepts=20
    elif(patient.age>=40 and patient.age<60):
        agepts=30
    else:
        agepts=40

    typepts=0
    if(patient.patient_type == 'emergency'):
        typepts=40
    elif(patient.patient_type=='appointment'):
        typepts=30
    elif(patient.patient_type=='senior'):
        typepts=20
    else:
        typepts=10
        
    basic_priority=20
    score=basic_priority+agepts+typepts
    return score


@transaction.atomic
def add_patient_to_queue(newpatient):
    new_score=calculate_priority_score(newpatient) 

    current_queue=ServingQueue.objects.filter(current_status='Waiting').order_by('-score','join_time')
 

    new_position=1
     
    for entry in current_queue:
        if new_score>=entry.score:
            break
        new_position+=1
    
    for entry in current_queue:
        if entry.position>=new_position:
            entry.position+=1
            entry.save()


    ServingQueue.objects.create(
        patient=newpatient,
        score=new_score,
        position=new_position,
        current_status='Waiting'
    )
    

@transaction.atomic
def remove_patient_from_queue(queue_entry,reason):

    if not isinstance(queue_entry, ServingQueue):
        raise ValueError("Expected a single ServingQueue instance, not a QuerySet")
    if reason in ['Left' , 'Cancelled' , 'Timeout','Served']:
        removed_pos=queue_entry.position
        queue_entry.delete()
        
        all_patients = ServingQueue.objects.all().order_by('position')  # get everything
    
        for patient in all_patients:
            if patient.current_status == 'Waiting' and patient.position > removed_pos:
                patient.position -= 1
                patient.save()


    elif reason in ['Serving']:
        queue_entry.current_status='Serving'
        queue_entry.save()
    else:
        raise ValueError (f"Unknown {reason}")
        
    
def served_patient(queue_entry):
    served = ServedQueue.objects.create(
        patient=queue_entry.patient,
        served_duration=datetime.time(0, 0)
    )

    remove_patient_from_queue(queue_entry, 'Served')
    return served 


def billing(served_entry,cons_fee=0,ext_charges=0,curr_status='Unpaid'):
   
    return Bill.objects.create(
        patient=served_entry,
        consultation_fee=cons_fee,
        extra_charges=ext_charges,
        status=curr_status
    )
   
    
