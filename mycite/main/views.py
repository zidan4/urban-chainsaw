from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def home(request):
  return HttpResponse("Hello, World!")

def page(request):
  my_items = ["Item 1", "Item 2", "Item 3"]
  return render(request, 'main.html', {'items': my_items})

def add(request):
  if request.method == 'POST':
    num1 = int(request.POST.get('num1', 0))
    num2 = int(request.POST.get('num2', 0))
    result = num1 + num2
    return render(request, 'result.html', {'result': result})
  return render(request, 'main.html') 
