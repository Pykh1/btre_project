from django.shortcuts import redirect, render
from django.contrib import messages,auth
from django.contrib.auth.models import User

# Create your views here.
def register(request):
    if request.method=='POST':
        # get form values 
        first_name=request.POST['first_name']
        last_name=request.POST['last_name']
        username=request.POST['username']
        email=request.POST['email']
        password=request.POST['password']
        password2=request.POST['password2']
        # check password validation
        if password==password2:
            
            #check username by bring user model and default by django
            if User.objects.filter(username=username).exists():
                messages.error(request,'that username is taken')
                return redirect('register')
            else:
                if User.objects.filter(email=email).exists():
                    messages.error(request,'that email is already exisit')
                    return redirect('register')
                else:
                    user=User.objects.create_user(first_name=first_name, last_name= last_name, username= username,email=email,password=password)
                    #login after register
                    user.save()
                    # auth.login(request,user)
                    messages.success(request,'you successfully created an account')
                    return redirect('login')
        else:
            #do somthing negative   
            messages.error(request,'password does not match')
            return redirect('register')
        



def login(request):
    if request.method=='POST':
        username=request.POST['username']
        password=request.POST['password']
        user=auth.authenticate(username=username,password=password)
        if user is not None:
            auth.login(request,user)
            messages.success(request,'you are now logged in')
            return redirect('dashboard')
        else:
            messages.error(request,'invalid credentials')
            return redirect('login')

    

    else:
        return render(request,'account/login.html')



def logout(request):
    return redirect('index')


def dashboard(request):
    return render(request,'account/dashboard.html')