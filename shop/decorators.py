
from django.http import HttpResponse

def admin_required(fun):
    def wrapper(request):
        if request.user.is_superuser == False:
            return HttpResponse("Admin user Only")
        else:
            return fun(request)
    return wrapper