from django.shortcuts import render
from sk.models import document
# Create your views here.
def base (request):
    if request.method=='POST':
        Party_size=request.POST['Party_size']
        Date=request.POST['Date']
        Time=request.POST['Time']
        document(Party_size=Party_size,Date=Date,Time=Time).save()
    return render(request,'base.html')
def about (request):
    return render(request,'about.html')
def menu (request):
    return render(request,'menu.html')
