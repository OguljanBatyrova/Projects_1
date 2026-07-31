from django.shortcuts import render
from .forms import DeliveryForm


def index(request):
    success_message = None

    if request.method == 'POST':
        form = DeliveryForm(request.POST)
        if form.is_valid():
            form.save()
            success_message = " Заявка принята! Мы свяжемся с вами."
            form = DeliveryForm()
    else:
        form = DeliveryForm()

    return render(request, 'coffee_app/main.html', {
        'form': form,
        'success_message': success_message,
    })

def delivery_order(request):
    return render(request, 'coffee_app/delivery.html')