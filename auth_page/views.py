from django.shortcuts import render,redirect

from django.contrib.auth import authenticate,login,logout
from .models import *
# Create your views here.
def loginpage(request):
    
    # if request.User.is_authenticated:
        
    #     return redirect("/billingsystem/displayproduct/")
    context = {
        "message" : ""
    }
    
    if request.method == "POST":
        
        auth_member = authenticate(username = request.POST["username"],password = request.POST["password"])
        print(auth_member)
        if auth_member is not None:
            login(request,auth_member)
            
            return redirect("billingsystem/displayproduct/")
        else:
            
            context = {
                "message": "invalid username or password"
            }
            
            return render(request,"loginpage.html",context)
    
    return render(request,"loginpage.html",context)

def logoutpage(request):
    logout(request)
    
    return redirect(request,"/")

def signuppage(request):
    
    context={
        "message":""
    }
    if request.method == "POST":
        exists_user = User.objects.filter(username=request.POST["username"])
        
        if len(exists_user) >0:
            
            context = {
                "message": "**User already exists"
                
            }
            return render(request,"signuppage.html",context)
        else:
            
            add_user = User(username = request.POST["username"],
                            password=request.POST["password"],
                            first_name = request.POST["f_name"],last_name=request.POST["l_name"],
                            email = request.POST["email"],mobile = request.POST["m_no"],
                            data_of_birth=request.POST["dob"])
            add_user.set_password(request.POST["password"])
            
            add_user.save()
            
            return redirect("/")
    return render(request,"signuppage.html",context)