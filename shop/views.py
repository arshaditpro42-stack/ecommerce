from django.shortcuts import render,redirect
from shop.models import Category,Product
from django.contrib.auth import authenticate,login,logout
from shop.forms import SignupForm,LoginForm,CategoryForm,ProductForm,StockForm
from django.contrib import messages
# Create your views here.
from django.utils.decorators import method_decorator
from django.contrib.auth.decorators import login_required
from shop.decorators import admin_required


from django.views import View
class Categories(View):
    def get(self,request):
           c=Category.objects.all()
           context={'categories':c}
           return render(request, 'categories.html',context)


class Products(View):
    def get(self,request,i):
           c=Category.objects.get(id=i)
           context={'category':c}
           return render(request, 'products.html',context)
    
class Productdetail(View):
    def get(self,request,i):
           p=Product.objects.get(id=i)
           context={'product':p}
           return render(request, 'productdetail.html',context)

class Register(View):
      def post(self,request):
        form_instance=SignupForm(request.POST,request.FILES)
        if form_instance.is_valid():
            form_instance.save()
        return redirect('shop:login')
      def get(self,request):
            form_instance=SignupForm()
            context={'form':form_instance}
            return render(request,'register.html',context)
      

class Login(View):
      def post(self,request):
            form_instance=LoginForm(request.POST)
         
            if form_instance.is_valid():
                  data=form_instance.cleaned_data
                  print(data)
                  u=data['username']
                  p=data['password']

                  
                  user=authenticate(username=u,password=p)
                  if user:
                        login(request,user)
                        return redirect('categories')
                  else:
                        messages.error(request, "login unsuccessfull,Invalid credentails..")
                        return redirect('shop:login')
                  
                  
      def get(self,request):
            form_instance=LoginForm
            context={'form':form_instance}
            return render(request,'login.html',context)
class Logout(View):
   def get(self,request):
        logout(request) # remove user from the session
        return redirect('shop:login')
   
@method_decorator(login_required,name='dispatch')
@method_decorator(admin_required,name='dispatch')
class Addcategory(View):
      def post(self,request):
        form_instance=CategoryForm(request.POST,request.FILES)
        if form_instance.is_valid():
            form_instance.save()
        return redirect('categories')
      def get(self,request):
            form_instance=CategoryForm()
            context={'form':form_instance}
            return render(request,'addcategory.html',context)

@method_decorator(login_required,name='dispatch')
class Addproduct(View):
      def post(self,request):
        form_instance=ProductForm(request.POST,request.FILES)
        if form_instance.is_valid():
            form_instance.save()
        return redirect('categories')
      def get(self,request):
            form_instance=ProductForm()
            context={'form':form_instance}
            return render(request,'addproduct.html',context)
      
@method_decorator(login_required,name='dispatch')
class Addstock(View):
      def post(self,request,i):
        p=Product.objects.get(id=i)
        form_instance=StockForm(request.POST,instance=p)
        if form_instance.is_valid():
            form_instance.save()
        return redirect('categories')
      def get(self,request,i):
            p=Product.objects.get(id=i)
            form_instance=StockForm(instance=p)
            context={'form':form_instance}
            return render(request,'addstock.html',context)