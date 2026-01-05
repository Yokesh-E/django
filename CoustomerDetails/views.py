# from django.shortcuts import render
# from .models import *
# from .forms import *
# # Create your views here.

# def addcustomer_details(request):
    
#     context={
#         "addcousto" : Customer_form()
#     }
#     if request.method == "POST":
#         customer_value = Customer_form(request.POST)
#         if customer_value.is_valid():
#             customer_value.save()
#     return render(request,"addcustomer.html",context)


# def orderspage(request):

#     context ={

#         "orderhere": Order_form()
#     }
#     # print(request.POST)

#     # choose_product = product_db.objects.get(id = request.POST["product_data"])
    
    

#     if request.method == "POST":

#         choose_product = product_db.objects.get(id = request.POST["product_data"])

#         total1 = float(request.POST["quantity"]) * float(choose_product.product_price)

#         gst_amount1 = total1 * choose_product.gst / 100 

#         grant_total = total1 + gst_amount1

#         order_total = Order_db(quantity = request.POST["quantity"],total=total1,
#         gst_amount = gst_amount1,grant_total = grant_total1,product_data_id = request.POST["product_data"],
#         customer_data_id = request.POST["customer_data"])

#         order_total.save()

#     return render(request,"ordercustomer.html",context)



from django.shortcuts import render
from .models import *
from .forms import *

# Create your views here.

def addcustomer_details(request):
    
    context={
        "addcousto" : Customer_form()
    }
    if request.method == "POST":
        customer_value = Customer_form(request.POST)
        if customer_value.is_valid():
            customer_value.save()
    return render(request,"addcustomer.html",context)

def orderpage(request):
    context = {
        "orderhere" : Order_form()
    }
    # print(request.POST["product_data"])
    # print(request.POST["quantity"])
    # print(request.POST["customer_data"])
    # choose_product = product_db.objects.get(id = request.POST["product_data"])
    # print(choose_product.gst)
    # if request.method == "POST":
    #     total1=float(request.POST["quantity"])* float(choose_product.product_price)
    #     gst_t=total1* choose_product.gst /100
    #     print(gst_t)
    #     grant_t=total1+gst_t
        
    

    #     order_total=Order_db(quantity = request.POST["quantity"],total=total1,
    #                                 gst_amount =gst_t,
    #                                 customer_data_id=request.POST["customer_data"],
    #                                 product_data_id=request.POST["product_data"],
    #                                 grant_total=grant_t) 
    #     order_total.save()
    #     print(order_total.grant_total)
    return render(request,"ordercustomer.html",context)