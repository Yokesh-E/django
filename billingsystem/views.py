from django.shortcuts import render,redirect
from django.contrib.auth.decorators import login_required
from .forms import *
from .models import *

# Create your views here.
@login_required(login_url="/")
def homepage(request):
    #context={"name":"yokesh","ph_no":6380369840}
    #context={"name":name,"name2":name1} 
    #context={"name":"karan","age":age}
    #context ={"number":[10,20,30,40,50]}
    return render(request,"home.html")

@login_required(login_url="/")
def contactpage(request):
    return render(request,"contact.html")

@login_required(login_url="/")       
def productpage(request):
    return render(request,"product.html")

@login_required(login_url="/")
def addproduct(request):
    context={"addproduct1":Product_form()}
    if request.method == "POST":
        product_value = Product_form(request.POST)
        if product_value.is_valid():
            product_value.save()
    return render(request,"addproduct.html",context)

@login_required(login_url="/")
def displayproduct(request):

    context={
        "alldetails":product_db.objects.all()
    }

    return render(request,"displayproduct.html",context)

@login_required(login_url="/")
def delete_row(request,id):

    selected_row = product_db.objects.get(id= id)
    selected_row.delete()
    return redirect("/billingsystem/displayproduct/")

@login_required(login_url="/")
def updaterow(request,id):
    selected_row = product_db.objects.get(id=id)
    context={
        "addproduct1":Product_form(instance=selected_row)
    }

    if request.method == "POST":
        product_value = Product_form(request.POST,instance=selected_row)

        if product_value.is_valid():
            product_value.save()

            return redirect("billingsystem/displayproduct/")
    return render(request,"addproduct.html",context)
def pagination_data(request):
    page_data = Custom_data.objects.all()
    
    paginator = paginator(page_data,1)
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)
    return render(request,"pagination.html",{"page_obj": page_obj})