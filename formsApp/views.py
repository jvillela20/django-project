from django.shortcuts import render
from django.http import HttpResponse

from django.template import loader

from .models import Login
from .forms import LoginForm

# Create your views here.
def index(request):
    context = {}
    template = loader.get_template("index.html");
    return HttpResponse(template.render(context, request));

def login(request):
    if request.method == "POST":
        form = LoginForm(request.POST or None)
        if form.is_valid():            
            form.save()
            print("Login Info Saved")
        else:
            print("Invalid Form")
        context = {}
        template = loader.get_template("index.html");
        return HttpResponse(template.render(context, request));

def loginDetails(request):
    details = Login.objects.all
    context = {"details": details}
    template = loader.get_template("login_details.html");
    return HttpResponse(template.render(context, request));