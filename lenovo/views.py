from django.shortcuts import render, redirect

from lenovo.models import Laptops


def home(request):
    return render(request,'home.html')


def insert(request):
    return render(request,'insert.html')


def insert_data(request):
    if request.method == 'POST':
        lp_name = request.POST['lp_name']
        lp_desc = request.POST['lp_desc']
        lp_img = request.FILES['lp_img']
        lp_qty = request.POST['lp_qty']
        lp_price = request.POST['lp_price']




        mine = Laptops(
          lp_name= lp_name,
          lp_desc= lp_desc,
          lp_img = lp_img,
          lp_qty = lp_qty,
          lp_price = lp_price,

        )

        mine.save()
        return redirect('/')


    return render(request,'insert.html')


def view_laptops(request):
    laptops = Laptops.objects.all()
    return render(request,'view_laptops.html', {"machine": laptops})


# Create your views here.
