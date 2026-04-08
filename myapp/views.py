# from django.shortcuts import render
# from django.http import HttpResponse

# # Create your views here.
# def index(request):
#     name = "Tizih"
#     context = {
#         'name': 'Tizih Marko',
#         'age': 120,
#         'nationality': 'British'
#     }
#     return render(request, 'index.html', {'name': name})


# ==============  BASIC WORD COUNTER PROJECT ========
from django.shortcuts import render
from .models import Feature

# Create your views here.
def index(request):
    feature1 = Feature()
    feature1.id = 0
    feature1.name = 'Royal Digital'
    feature1.details = 'Royal Digital: Majestic snow-capped mountains reaching towards the endless sky, showcasing natures raw beauty and power '

     
    return render(request, 'index.html', {'feature': feature1})

def counter(request):
    text = request.POST['text']
    numOfWords = len(text.split())
    return render(request, 'counter.html', {'amount': numOfWords})

