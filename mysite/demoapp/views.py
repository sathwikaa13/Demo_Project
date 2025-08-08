from django.shortcuts import render

# Create your views here.
def homePage(request):
    context={
        'name':'Polsani Sathwika',
        'stud_id':'23R1A67N7',
        'Email':'sathwikarao05@gmail.com',
        'Phone_number':'9963215796'

    }
    return render(request,'index.html',context)

def aboutUs(request):
    return render(request,'about.html')
def servicePage(request):
    return render(request, 'service.html')
def contactus(request):
    return render(request, 'contact.html')

def addition(request):
    if request.method == 'POST':
        var1 = int(request.POST['fvalue1'])
        var2 = int(request.POST['fvalue2'])
        result = var1+var2
        return render(request, 'result.html',{'addresult':result})
    