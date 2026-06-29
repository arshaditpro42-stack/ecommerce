from django.shortcuts import render
from shop.models import Product
from django.db.models import Q
# Create your views here.
from django.views import View

class SearchView(View):
    def get(self,request):
        query=request.GET['q']
        p=Product.objects.filter(Q(name__icontains=query) |
                                 Q(description__icontains=query) |
                                 Q(price__icontains=query))
        context={'products':p}
        return render(request,'search.html',context)
