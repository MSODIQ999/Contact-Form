from django.shortcuts import render, redirect
from .models import Xabar


def forma(request):
    if request.method == 'POST':
        ism = request.POST.get('ism', '').strip()
        familiya = request.POST.get('familiya', '').strip()
        telefon = request.POST.get('telefon', '').strip()
        email = request.POST.get('email', '').strip()
        xabar_matni = request.POST.get('xabar', '').strip()

        if ism and familiya and telefon and email and xabar_matni:
            Xabar.objects.create(
                ism=ism,
                familiya=familiya,
                telefon=telefon,
                email=email,
                xabar=xabar_matni,
            )
            return redirect('xabarlar_royxati')

    return render(request, 'forma.html')


def xabarlar_royxati(request):
    xabarlar = Xabar.objects.all()
    return render(request, 'xabarlar.html', {'xabarlar': xabarlar})
