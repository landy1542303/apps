from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import user_passes_test
from .models import Klient, LTR
from .datawork import GetKlients

from django.http import HttpResponse


def home(request):
    return HttpResponse("")


def admin_klients(request):
    klients = Klient.objects.all()

    countries = klients.values_list('country', flat=True).distinct().order_by('country')
    regions = klients.values_list('region', flat=True).distinct().order_by('region')
    ltrs = klients.values_list('ltr__region', flat=True).distinct().order_by('ltr__region')
    buyouts = ['YES', 'NO']

    return render(request, 'klients.html', {
        'klients': klients,
        'filter_countries': countries,
        'filter_regions': regions,
        'filter_ltrs': ltrs,
        'filter_buyouts': buyouts,
    })


def superuser_required(view_func):
    return user_passes_test(lambda u: u.is_superuser)(view_func)


@superuser_required
def datawork(request):
    klients = Klient.objects.all()
    ltrs = LTR.objects.all()
    return render(request, "datawork.html", {"klients": klients, "ltrs": ltrs})


def save_klient(request):
    if request.method == "POST":
        klient_id = request.POST.get("id")
        nickname = request.POST.get("nickname")
        team = request.POST.get("team")
        region = request.POST.get("region")
        role = request.POST.get("role")
        country = request.POST.get("country")
        ltr = request.POST.get("ltr")
        contract_expiration = request.POST.get("contract_expiration")
        buyout = request.POST.get("buyout")
        date_of_birth = request.POST.get("date")  # Correct key

        if not date_of_birth:
            # optional: add a message here
            return redirect("datawork")

        if klient_id:  # Update existing
            klient = get_object_or_404(Klient, id=klient_id)
        else:  # Create new
            klient = Klient()

        # Assign fields
        klient.nickname = nickname
        klient.team = team
        klient.region = region
        klient.role = role
        klient.country = country
        klient.ltr_id = ltr
        klient.contract_expiration = contract_expiration or None
        klient.buyout = buyout
        klient.date = date_of_birth  # assign correctly
        klient.save()
        return redirect("datawork")


def delete_klient(request, id):
    if request.method == "POST":
        klient = get_object_or_404(Klient, id=id)
        klient.delete()
    return redirect("datawork")
