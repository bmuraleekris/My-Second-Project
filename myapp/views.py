from django.shortcuts import render,redirect,get_object_or_404
from django.http import HttpResponse
from .forms import RegistrationForm,ProfileForm,ProductForm,TaskForm
from .models import userRegistration,Profile,Products, Task

# Create your views here.
def home(request):
    return HttpResponse("<h1> Welcome to Start Page </h1>")
def hello (req):
    return HttpResponse ("<h1> Hello How are you </h> <p> I am fine </P>")
def greet (req,name):
    return HttpResponse (f"Hello ,{name}!!!")
def indexpage(req):
    return render (req,'index.html')
def templatesample(req):
    context={'message': "Hello This is a sample msg from me",'Greet':"good evening"}
    return render (req,'template.html',context)
def sampleloop (req):
    mylist = [1,2,3,4,5]
    return render (req,'sampleloop.html',{'mylist':mylist})
def samplecondition (req):
    num = 5
    return render (req,'condition.html',{"data":num})
def register(request):
    if request.method=='POST':
        regform=RegistrationForm(request.POST)
        print(regform)
        if regform.is_valid():
            username=regform.cleaned_data['username']
            email=regform.cleaned_data['email']
            password=regform.cleaned_data['password']
            user=userRegistration(username=username,email=email,password=password)
            user.save()
            print(username,email,password)
    else:
        regform=RegistrationForm()
        print(regform)
    return render (request,'register.html',{'form': regform})


def addprofile(request):
    if request.method=='POST':
        form=ProfileForm(request.POST,request.FILES)
        if form.is_valid():
            name=form.cleaned_data['name']
            picture=form.cleaned_data['profile_picture']
            Prof=Profile(name=name, profile_picture=picture)
            Prof.save()
        Profiles=Profile.objects.all()
        print(Profiles)
            #select * from Profiles
    else:
            form=ProfileForm
    return render (request,'profile.html',{'form':form,'profiles':Profiles})

def productmain(request):
    return render ( request,"productslanding.html")

def addproduct(request):
    if request.method=='POST':
        form=ProductForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect ('product')
        print(form)
            
    else:
            form=ProductForm
    return render (request,'addproduct.html',{'form':form,})

def productlist(request):
    data=Products.objects.all
    return render (request,'productlist.html',{'products':data})

def productedit(request,id):
    product=get_object_or_404(Products,id=id)
    form=ProductForm(request.POST or None,instance=product)
    if form.is_valid():
        form.save ()
        return redirect('product_list')
    return render (request,'productupdate.html',{'form':form})

def productdelete(request, id):
    product = get_object_or_404(Products, id=id)
    if request.method == "POST":
        product.delete()
        return redirect('product_list')
    
    return render(request, 'productdelete.html', {'product': product})

def addtask(request):
    if request.method=='POST':
        form=TaskForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect ('task')
        print(form)
            
    else:
        form=TaskForm
    return render (request,'Taskmanager/addtask.html',{'form':form,})
def taskview(request):
    tasks=Task.objects.all().order_by('-created_at')
    return render (request,'Taskmanager/viewtask.html',{'tasks':tasks})

def task_toggle(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    task.is_completed = not task.is_completed # Flips True to False or vice versa
    task.save()
    return redirect('task')

def task_delete(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    task.delete()
    return redirect('task')