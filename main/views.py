from django.shortcuts import render

def home(request):
    context = {
        'message': 'This is dynamic data from Django'
    }
    return render(request, 'main/home.html', context)