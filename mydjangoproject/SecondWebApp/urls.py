from django.urls import path
from . import views  # Import views from the current app

urlpatterns = [
    path('student_data/', views.student_datas, name='student_data'),
]

