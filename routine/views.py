from django.shortcuts import render,redirect

from .forms import *
from .models import *
from datetime import date,time,timedelta

# Get the current local date and time
# current_datetime = datetime.now()
# print("Current Date and Time:", current_datetime)

# Create your views here.
def display_s(request):
    context ={
        "dis_s": Schedule_db.objects.all()
        
    }
    c_d = date.today()
    print(c_d)
    
    yesterday = c_d - timedelta(days=1)
    print(yesterday)

    s_d = Schedule_db.objects.filter(schedule_date = yesterday )
    s_d.delete()
    
    #s1= Schedule_db.objects.get(schedule_date = s_d)
    #print(s_d['schedule_date'])
    # if s1 < c_d:
    #     # s_d.delete() 
    #     print(s1)   
    return render(request,"schedules.html",context)

def adds(request):
    #print(request.POST)
    if request.method == "POST":
        s_add = Schedule_db(schedule_name=request.POST["s_name"],schedule_date=request.POST["s_date"],
                        schedule_time=request.POST["s_time"])
        
        s_add.save()
    
    return render(request,"addschedule.html")

def delete_s(request,id):
    
    del_s=Schedule_db.objects.get(id=id)
    del_s.delete()
    
    return redirect("/routine/display/")

def update_sc (request,id):
    select_s=Schedule_db.objects.get(id=id)
    context={
        "add_sc" : Routine_form(instance=select_s)
    }
    if request.method == "POST":
        val_s=Routine_form(request.POST,instance=select_s)
        if val_s.is_valid():
            val_s.save()
            return redirect("/routine/display/")
    return render(request,"addschedule.html",context)
            