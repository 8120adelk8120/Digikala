from django.shortcuts import render, redirect
from .models import Product , Category
from django.contrib.auth import authenticate , login , logout
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from django import forms
from .forms import SignupForm , UpdateUserForm , UpdatePasswordForm

def category_summary(request):
    all_cat = Category.objects.all()
    return render(request,'category_summary.html',{'category': all_cat})
    


def helloworld(request):
    all_product = Product.objects.all()
    return render(request,'index.html',{'products': all_product}) 


def about(request):
    return render(request, 'about.html')


def login_user(requset):
    if requset.method=="POST":
        username=requset.POST['username']
        password=requset.POST['password']
        
        user = authenticate(requset , username=username , password=password)
        if user is not None:
            login(requset, user)
            messages.success(requset, ("با موفقیت وارد شدید"))
            return redirect("home")
        else:
            messages.success(requset, ("مشکلی در لاگین وجود داشت"))
            return redirect("home")  
    else:
        return render(requset, 'login.html')

def logout_user(request):
    logout(request)
    messages.success(request , ("با موفقیت خارج شدید"))
    return redirect("home")

def signup_user(request):
    form = SignupForm()
    if request.method == "POST":
        form = SignupForm(request.POST)
        if form.is_valid():
            form.save()
            username = form.cleaned_data['username']
            password1 = form.cleaned_data['password1']
            user = authenticate(request , username=username , password=password1)
            login(request, user)
            messages.success(request, ("اکانت شما ساخته شد"))
            return redirect("home") 
        else:
            messages.success(request, ('مشکلی در ثبت نام وجود دارد'))
            return redirect("signup")
    else:    
        return render(request,'signup.html', {'form': form}) 
    
def update_user(request):
    if request.user.is_authenticated:
        current_user = User.objects.get(id=request.user.id)
        user_form = UpdateUserForm(request.POST or None , instance = current_user)
        
        if user_form.is_valid():
            user_form.save()
            login(request, current_user)
            messages.success(request , 'پروفایل ویرایش شد')
            return redirect('home')
        return render(request , 'update_user.html' ,{'user_form': user_form})
    else:
        messages.success(request , 'ابتدا لاگین شوید')
        return redirect('home')  
    
    
def update_password(request):
    if request.user.is_authenticated:
        current_user = request.user
        
        if request.method == 'POST':
            form = UpdatePasswordForm(current_user , request.POST)
            
            if form.is_valid():
                form.save()
                messages.success(request , 'رمز با موفقیت ویرایش شد')
                login(request , current_user)
                return redirect('update_user')
            else:
                for error in list(form.errors.values()):
                    messages.error(request ,error)
                return redirect('update_password')        
        else:
            form = UpdatePasswordForm(current_user)
            return render(request,'update_password.html',{'form':form})
    else:
        messages.success(request , 'اول باید لاگین بشی!')
        return redirect('home')
        
    
def product(request,pk):
    product = Product.objects.get(id=pk)
    return render(request,'product.html',{'product': product})    

def category(request,cat):
    cat = cat.replace("-"," ")
    try:
        category = Category.objects.get(name=cat)
        products = Product.objects.filter(category=category)
        return render(request,'category.html',{'product': products,'category': category})    
    except:
        messages.success(request, ('دسته بندی وجود ندارد'))
        return redirect("home")
    
    