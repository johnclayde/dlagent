from django.shortcuts import render

# Create your views here.
from .models import Aigent
from rest_framework import viewsets
from .serializers import AigentSerializer


#def blog_list(request):
#    blogs = Blog.objects.all()
#    context = {'blogs': blogs}

#    return render(request, 'blog/blog_list.html', context)

# create a class for the Aigent model viewsets
class AigentView(viewsets.ModelViewSet):
    serializer_class = AigentSerializer
    queryset = Aigent.objects.all()
