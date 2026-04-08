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

# Create your views here.
def index(request):
     
    return render(request, 'index.html')

def counter(request):
    text = request.POST['text']
    numOfWords = len(text.split())
    return render(request, 'counter.html', {'amount': numOfWords})

