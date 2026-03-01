from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login
from AdminApp.models import *
from WebApp.models import *
from django.utils.datastructures import MultiValueDictKeyError
from django.core.files.storage import FileSystemStorage

# Create your views here.
def dashboard(request):
    return render(request,'dashboard.html')
#-----------------------------------------------------------------------------------------------------------------------

def add_category(request):
    return render(request,'add_category.html')

def save_category(request):
    if request.method=='POST':
        name=request.POST.get("cname")
        des=request.POST.get("desc")
        img=request.FILES['cimg']
        obj=CategoryDB(CategoryName=name,Description=des,CategoryImage=img)
        obj.save()
        return redirect(add_category)


def view_category(request):
    cat=CategoryDB.objects.all()
    return render(request,'view_category.html',
                  {'cat':cat})

def edit_category(request,c_id):
    cat=CategoryDB.objects.get(id=c_id)
    return render(request,'edit_category.html',
                  {'cat':cat})

def update_category(request,c_id):
    if request.method=='POST':
        name=request.POST.get("cname")
        des=request.POST.get("desc")
        try:
            img = request.FILES['cimg']
            fs=FileSystemStorage()
            x=fs.save(img.name,img)
        except MultiValueDictKeyError:
            x=CategoryDB.objects.get(id=c_id).CategoryImage
        CategoryDB.objects.filter(id=c_id).update(CategoryName=name,Description=des,CategoryImage=x)
        return redirect(view_category)

def delete_category(request,c_id):
    cat=CategoryDB.objects.filter(id=c_id)
    cat.delete()
    return redirect(view_category)

#-----------------------------------------------------------------------------------------------------------------------



def add_products(request):
    cat=CategoryDB.objects.all()
    return render(request,'add_products.html',
                  {"cat":cat})

def save_products(request):
    if request.method=="POST":
        name=request.POST.get("pname")
        desc=request.POST.get("desc")
        price=request.POST.get("price")
        category=request.POST.get("category")
        img=request.FILES["pimg"]
        product=ProductDB(ProductName=name,Description=desc,Price=price,Category_Name=category,Product_Image=img)
        product.save()
        return redirect(add_products)


def view_products(request):
    pro=ProductDB.objects.all()
    return render(request,'view_products.html',
                  {"pro":pro})

def edit_products(request,p_id):
    pro=ProductDB.objects.get(id=p_id)
    return render(request,'edit_products.html',
                  {"pro":pro})

def update_products(request,p_id):
    if request.method=="POST":
        name=request.POST.get("pname")
        desc=request.POST.get("desc")
        price=request.POST.get("price")
        category=request.POST.get("category")
        try:
            img=request.FILES["pimg"]
            fs=FileSystemStorage()
            x=fs.save(img.name,img)
        except MultiValueDictKeyError:
            x=ProductDB.objects.get(id=p_id).Product_Image
        ProductDB.objects.filter(id=p_id).update(ProductName=name,Description=desc,Price=price,Category_Name=category,Product_Image=x)
        return redirect(view_products)

def delete_products(request,p_id):
    pro=ProductDB.objects.filter(id=p_id)
    pro.delete()
    return redirect(view_products)




#-----------------------------------------------------------------------------------------------------------------------

def admin_login_page(request):
    return render(request,'admin_login.html')

def admin_login(request):
    if request.method=='POST':
        uname=request.POST.get("username")
        pswd=request.POST.get("password")

        if User.objects.filter(username__contains=uname).exists():
            user=authenticate(username=uname,password=pswd)
            if user is not None:
                login(request,user)
                request.session['username']=uname
                request.session['password']=pswd
                return redirect(dashboard)
            else:
                return redirect(admin_login_page)
        else:
            return redirect(admin_login_page)


def admin_logout(request):
    del request.session['username']
    del request.session['password']
    return redirect(admin_login_page)

#-----------------------------------------------------------------------------------------------------------------------

def contact_view(request):
    contact=ContactDB.objects.all()
    return render(request,'view_contact.html',
                  {
                      'contact':contact
                  })
