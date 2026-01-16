from django.urls import path
from .views import add_plantation, list_plantations, add_monitoring
from .views import add_plantation_form
from .views import view_plantations
from .views import add_monitoring_form
from .views import view_monitoring
from .views import home 

urlpatterns = [
    path("",home),
    path("api/plantation/add/", add_plantation),
    path("api/plantation/list/", list_plantations),
    path("api/monitoring/add/", add_monitoring),
    path("plantation/add/", add_plantation_form),
    path("plantation/view/",view_plantations),
    path("monitoring/add/",add_monitoring_form),
    path("monitoring/view/",view_monitoring),
    
]