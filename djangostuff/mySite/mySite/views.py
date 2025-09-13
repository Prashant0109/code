 
from django.http import HttpResponse,HttpResponseRedirect
from django.shortcuts import render,redirect
from service.models import Service
from news.models import News
from django.core.paginator import Paginator
#from form import UsersForm


def home(request):    
    data ={"title":"Home Page",
           "heading":"Welcome",
           "cList" : ['A','B','C'],
           'cityList' :[
               {'name':'Aurangabad','population':1000},
               {'name':'Pune','population':2000},
               {'name':'Mumbai','population':10000},
               {'name':'Nashik','population':800},
           ]
           }
    
    if request.method == "GET":
        search = request.GET.get("search")
        if search!=None:
            serviceList = Service.objects.filter(service_title__icontains = search)
        else :
            serData = Service.objects.all().order_by("-service_title")
            page = Paginator(serData,2)
            page_no = request.GET.get('page')
            serviceList = page.get_page(page_no)
    
        newsList = News.objects.all()
        return render(request,"index.html",{"serviceList":serviceList,"newsList":newsList})

def contactus(request):
    return render(request,"contact.html")

def property(request):
    return render(request,"properties.html")

def property_details(request):
    return render(request,"property-details.html")

def form_submit(request):
    data = {}
    try:
        # name = request.GET['name']
        # email = request.GET['email']
        # subject = request.GET['subject']
        # message = request.GET['message']
        
        # name = request.GET.get('name')
        # email = request.GET.get('email')
        # subject = request.GET.get('subject')
        # message = request.GET.get('message')
        if request.method == 'POST':
         name = request.POST.get('name')
        email = request.POST.get('email')
        subject = request.POST.get('subject')
        message = request.POST.get('message')
        data = {
            "name" : name,
            "email" : email,
            "subject" : subject,
            "message" : message,
        }
        url = '/aboutus/?output={}'.format(data)
        
        return redirect(url)
    except:
        print(e)
        
    return render(request,"frmForm.html",{"data":data})

def calculator(request):
    data = {}
    try:
        if request.method == 'POST':
            value1 = request.POST.get('value1')
            value2 = request.POST.get('value2')
            seloperator = request.POST.get('seloperator')
            if seloperator == "+":
                output = eval(value1) + eval(value2)
            elif seloperator == '-':
                output = eval(value1)- eval(value2)
            elif seloperator == '*':
                output = eval(value1)* eval(value2)
            elif seloperator == '/':
                output = eval(value1)/ eval(value2)
            else:
                output = 0
            data = {
                "value1":value1,
                "value2":value2,
                "seloperator":seloperator,
                "output":output,
            }
        return render(request,"calculator.html",{"data":data})
    except:
        pass
    return render(request,"calculator.html",{"data":data})

def submitForm(request):
    try:
        if request.method == 'POST':
            name = request.POST.get('name')
        email = request.POST.get('email')
        subject = request.POST.get('subject')
        message = request.POST.get('message')
        data = {
            "name" : name,
            "email" : email,
            "subject" : subject,
            "message" : message,
        }
        url = '/submitForm/?output={}'.format(data)
        
        ##return redirect(url)
        
        return HttpResponse(url)
    except:
        pass

def aboutus(request):
    if request.method == 'GET':
        output = request.GET.get('output')
    return HttpResponse(output)

def course(request):
    return HttpResponse("Course")

def courseDetail(request,courseid):
    return HttpResponse("detail{}".format(courseid))

def courseDetailStr(request,courseid):
    return HttpResponse("str{}".format(courseid))


def courseDetailSlg(request,courseid):
    return HttpResponse("slug{}".format(courseid))
    
def evenOdd(request):
    output = ""
    try:
        if request.method == 'POST':
            val1 = eval(request.POST.get('value1'))
            if val1 % 2 == 0:
                output = "Even"
            else:
                output = "Odd"
    except:
        pass
    return render(request, "evenodd.html",{"output":output})
    
def newsdetails(request,newsid):
    newsDetail = News.objects.get(id=newsid)
    return render(request,"news_details.html",{"output":newsDetail})    
    
def marksheet(request):
    data = {}
    try:
        if request.method == 'POST':
            math = eval(request.POST.get('math'))    
            marathi = eval(request.POST.get('marathi'))    
            english = eval(request.POST.get('english'))    
            science = eval(request.POST.get('science'))    
            history = eval(request.POST.get('history'))    
            computer = eval(request.POST.get('computer'))
            
            total_sub = 6
            total_marks = total_sub * 100
            total = math+ english+ marathi+ science+history+computer
            average = ((total/total_marks) *100)
            division = ""
            if average > 40 and average < 50:
                division = "C"
            elif average >= 50 and average < 65:
                division = "B"
            elif average >= 65 and average <=85 :
                division = "A"
            elif average >85 and average <=100 :
                division = "A+"
                
            
            data = {
                "math" : math,
                "marathi" : marathi,
                "science" : science,
                "history" : history,
                "computer" : computer,
                "english" : english,
                "average" : average,
                "obtain" : total,
                "division" : division,
            }
        return render(request, "marksheet.html",{"data":data})
    except:
        pass
    
    return render(request,"marksheet.html",{"data":data  })