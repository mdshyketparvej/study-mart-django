from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import QuickSignup
# Create your views here.
def course(request):
    return HttpResponse('Welcome to django world')

def data_science(request):
    avaiable_topics = {'dcourse': ['python','django','deployment','github','fastapi','drf']}
    return render(request, 'courses/datascience.html', avaiable_topics)

def big_data(request):
    return render(request, 'courses/bigdata.html')

def data_analysis(request):
    return render(request, 'courses/dataanalysis.html')

def deep_learning(request):
    if request.method == "POST":
        # print("POST DATA:", request.POST)
        name = request.POST.get("name","").strip()
        phone = request.POST.get("phone","").strip()
        email = request.POST.get("email","").strip()
        preference = request.POST.get("preference")
        remember_me = request.POST.get("remember_me") == "on"

        if not preference:
            return render(request,"courses/dl.html",{
                     "error": "Please enter your Email or Phone."})

        # if preference == "email" and not email:
        #          return render(request,"courses/dl.html",{
        #              "error": "Please enter your email address."
        #          })
        # if preference == "phone" and not phone:
        #      return render(request,"courses/dl.html", {
        #           "error": "Please enter your phone number."
        #      })
        # remember_me = True if request.POST.get("remember_me") == "on" else False

        QuickSignup.objects.create(
            name=name,
            phone=phone,
            email=email,
            preference=preference,
            remember_me=remember_me,
        )
        return redirect("dl")
    return render(request, 'courses/dl.html')

