from platform import uname

from django.shortcuts import render,redirect
from AdminApp.models import *
from WebApp.models import *
from django.contrib import messages

# Create your views here.
def home(request,):
    categories=CategoryDB.objects.all()
    cart_count = 0
    uname = request.session.get('Username')
    if uname:
        cart_count = CartDB.objects.filter(Username=uname).count()
    return render(request,'home.html',
                  {
                      'categories':categories,
                      'cart_count':cart_count
                  })

def about(request):
    categories=CategoryDB.objects.all()

    cart_count = 0
    uname = request.session.get('Username')
    if uname:
        cart_count = CartDB.objects.filter(Username=uname).count()
    return render(request,'about.html',
                  {'cart_count':cart_count,
                   'categories': categories})

def products(request):
    products=ProductDB.objects.all()
    categories=CategoryDB.objects.all()
    cart_count = 0
    uname = request.session.get('Username')
    if uname:
        cart_count = CartDB.objects.filter(Username=uname).count()
    return render(request,'products.html',
                  {
                      'products':products,
                      'categories':categories,
                      'cart_count':cart_count
                  })

def filtered_products(request,cat_name):
    filtered_products=ProductDB.objects.filter(Category_Name=cat_name)
    categories=CategoryDB.objects.all()
    cart_count = 0
    uname = request.session.get('Username')
    if uname:
        cart_count = CartDB.objects.filter(Username=uname).count()
    return render(request,'filtered_products.html',
                  {
                      'filtered_products':filtered_products,
                      'categories': categories,
                      'cart_count':cart_count

                  })

def single_product(request,p_id):
    single_product=ProductDB.objects.get(id=p_id)
    categories=CategoryDB.objects.all()
    cart_count = 0
    uname = request.session.get('Username')
    if uname:
        cart_count = CartDB.objects.filter(Username=uname).count()
    return render(request,'single_product.html',
                  {
                      'single_product':single_product,
                      'categories': categories,
                      'cart_count':cart_count

                  })

def contact(request):
    categories=CategoryDB.objects.all()

    cart_count = 0
    uname = request.session.get('Username')
    if uname:
        cart_count = CartDB.objects.filter(Username=uname).count()
    return render(request,'contact.html',
                  {'cart_count':cart_count,
                   'categories':    categories
                                                })

def save_contact(request):
    if request.method=='POST':
        cname=request.POST.get("name")
        cemail=request.POST.get("email")
        csubject=request.POST.get("subject")
        cmsg=request.POST.get("message")
        obj=ContactDB(Name=cname,Email=cemail,Subject=csubject,Message=cmsg)
        obj.save()
        return redirect(contact)

def signin(request):
    return render(request,'signin.html')


def signup(request):
    return render(request,'signup.html')

def save_signup(request):
    if request.method=='POST':
        username=request.POST.get("uname")
        email=request.POST.get("email")
        password1=request.POST.get("pswd")
        password2=request.POST.get("cpswd")
        obj=SignupDB(Username=username,Email=email,Password=password1,Confirm_Password=password2)
        if SignupDB.objects.filter(Username=username,Password=password1).exists():
            messages.error(request,"Username already exists!")
            return  redirect(signup)
        elif SignupDB.objects.filter(Email=email).exists():
            messages.error(request,"Email already exists!")
            return  redirect(signup)
        obj.save()
        messages.success(request,"Registered Successfully...")
    return  redirect(signin)

def user_login(request):
    if request.method=="POST":
        usrname=request.POST.get("uname")
        passwd=request.POST.get("pswd")
        if SignupDB.objects.filter(Username=usrname,Password=passwd).exists():
            request.session['Username']=usrname
            request.session['Password']=passwd
            messages.success(request,"Logged in Successfully...")
            return  redirect(home)
        else:
            messages.error(request,"Invalid Username or Password...")
            return redirect(signin)
    return redirect(signin)

def user_logout(request):
    del request.session['Username']
    del request.session['Password']
    return redirect(home)



def cart(request):
    categories = CategoryDB.objects.all()
    cart_count = 0
    uname = request.session.get('Username')
    if uname:
        cart_count = CartDB.objects.filter(Username=uname).count()
    data=CartDB.objects.filter(Username=request.session['Username'])
    sub_total=0
    delivery=0
    grand_total=0
    for i in data:
        sub_total += i.TotalPrice
        if sub_total > 1000:
            delivery=0
        elif sub_total > 500:
            delivery=50
        else:
            delivery=100
        grand_total=sub_total+delivery
    return render(request,'cart.html',
                  {'data':data,
                            'sub_total':sub_total,
                            'delivery':delivery,
                            'grand_total':grand_total,
                            'categories': categories,
                            'cart_count': cart_count
                   })


def save_cart(request):
    if request.method=='POST':
        uname=request.POST.get("uname")
        pname=request.POST.get("pname")
        quantity=request.POST.get("quantity")
        price=request.POST.get("price")
        total=request.POST.get("total")
        pro=ProductDB.objects.filter(ProductName=pname).first()
        pimg=pro.Product_Image if pro else None
        obj=CartDB(Username=uname,ProductName=pname,Quantity=quantity,Price=price,TotalPrice=total, ProductImage=pimg)
        obj.save()
    return redirect(cart)

def delete_cart_items(request,c_id):
    items=CartDB.objects.filter(id=c_id)
    items.delete()
    return redirect(cart)
