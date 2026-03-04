# from django.urls import path
# from . import views
# urlpatterns = [
#     path('', views.register, name='register'),
#     path('home/',views.home,name='home'),
#     path('login/', views.login_view, name='login'),
#     path('logout/', views.logout_view, name='logout'),
# ]

# from django.urls import path
# from rest_framework_simplejwt.views import (
#     TokenObtainPairView,
#     TokenRefreshView,
# )

# urlpatterns = [
#     path('token/',TokenObtainPairView.as_view(),name='token_obtain_pair'),
#     path('token/refresh/',TokenRefreshView.as_view(),name='token_refresh'),
# ]

from django.urls import path
from . import views

urlpatterns=[
    path('employee_listt/',views.employee_listt,name='employee_listt'),
    path('employee_list/<int:pk>/',views.employee_list,name='employee_list')
    ]