from django.shortcuts import render

# Create your views here.
def index(request):
    data={'title':'Main page!!',
          'values':['some','other','values'],
          'obj':{
              'car':'BMW',
              'age': 20
    
          } 
    }
    return render(request,'main/index.html',data)
    
def about(request):
    return render(request,'main/about.html')

def contact(request):
    return render(request,'main/contact.html')