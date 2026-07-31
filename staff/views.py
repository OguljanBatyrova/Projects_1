from django.shortcuts import render

from coffee_app.models import Delivery
# Create your views here.
def staff(request):
    all_staff=Delivery.objects.all().order_by('-created_at')
    return render(request,'staff/staff.html',{'all_staff':all_staff})

