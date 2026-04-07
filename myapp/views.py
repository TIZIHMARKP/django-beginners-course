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


from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def index(request):
    context = {
        'name': 'Tizih Marko',
        'age': 120,
        'nationality': 'British'
    }
    return render(request, 'index.html', context)