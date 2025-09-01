

from django.http import HttpResponse

def msg(request):
    return HttpResponse("Hello, this is a simple response!")
