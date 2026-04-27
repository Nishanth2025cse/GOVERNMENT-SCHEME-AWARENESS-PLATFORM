from django.urls import path
from views import index, check_eligibility

urlpatterns = [
    path('', index, name='index'),
    path('check_eligibility', check_eligibility, name='check_eligibility'),
]
