from django.urls import path, include
from aigent import views
from rest_framework import routers

# create a router object
router = routers.DefaultRouter()

# register the router
router.register(r'aigents',views.AigentView, 'aigents')

urlpatterns = [
    # path('aigent_list', views.aigent_list),
    path('api/', include(router.urls)),
]

