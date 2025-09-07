from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout
from .forms import RegistrationForm, LoginForm
from .models import Lege, LegeSalvata
from django.views.decorators.http import require_POST
from django.contrib.auth.decorators import login_required
from django.contrib import messages
import json
import os
from django.conf import settings
import re
import html 

def acasa_view(request):
    return render(request, 'acasa.html')

def register_view(request):
    if request.method == 'POST':
        form = RegistrationForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()
            login(request, user)
            return render(request, 'register.html', {'form': RegistrationForm(), 'show_alert': True})
    else:
        form = RegistrationForm()
    return render(request, 'register.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            login(request, form.cleaned_data['user'])
            return redirect('home')
    else:
        form = LoginForm()
    return render(request, 'login.html', {'form': form})

def logout_view(request):
    logout(request)
    return redirect('login')

@login_required
def cautare_legislatie(request):
    legi = Lege.objects.filter(in_vigoare='da')

    denumire = request.GET.get('denumire')
    data = request.GET.get('data_intrarii_in_vigoare')
    autoritate = request.GET.get('autoritate_emitenta')
    uat = request.GET.get('uat')
    adoptat = request.GET.get('adoptat_de')
    domeniu = request.GET.get('domeniu')
    legi = legi.order_by('denumire')

    if denumire:
        legi = legi.filter(denumire__icontains=denumire)
    if data:
        legi = legi.filter(data_intrarii_in_vigoare=data)
    if autoritate:
        legi = legi.filter(autoritate_emitenta=autoritate)
    if uat:
        legi = legi.filter(uat=uat)
    if adoptat:
        legi = legi.filter(adoptat_de=adoptat)
    if domeniu:
        legi = legi.filter(domeniu=domeniu)

    context = {
        'legi': legi,
        'distinct_autoritati': Lege.objects.values_list('autoritate_emitenta', flat=True).distinct(),
        'distinct_uat': Lege.objects.values_list('uat', flat=True).distinct(),
        'distinct_domeniu': Lege.objects.values_list('domeniu', flat=True).distinct(),
    }

    return render(request, 'acasa.html', context)

def detalii_lege(request, pk):
    lege = get_object_or_404(Lege, pk=pk)
    toate_versiunile = Lege.objects.filter(denumire=lege.denumire)
    lege_curenta = toate_versiunile.filter(in_vigoare='da').first()
    versiuni_anterioare = toate_versiunile.filter(in_vigoare='nu').order_by('-data_iesirii_din_vigoare')

    termeni_path = os.path.join(settings.BASE_DIR, 'static', 'data', 'termeni.json')
    with open(termeni_path, encoding='utf-8') as f:
        termeni_data = json.load(f)

    continut_original = html.unescape(lege.continut)

    for t in termeni_data['termeni']:
        termen = re.escape(t['termen'])
        explicatie = html.escape(t['explicatie'])

        pattern = re.compile(rf'\b({termen})\b', re.IGNORECASE)

        def replacement(match):
            cuvant = match.group(1)
            return (
                f'<span class="highlighted-term" onclick="toggleExplicatie(this)">{cuvant}</span>'
                f'<span class="explicatie_hidden">{explicatie}</span>'
            )

        continut_original = pattern.sub(replacement, continut_original)

    context = {
        'lege': lege,
        'versiuni_anterioare': versiuni_anterioare,
        'lege_curenta': lege_curenta,
        'continut_modificat': continut_original,
    }

    return render(request, 'detalii_lege.html', context)

@login_required
def salveaza_lege(request, lege_id):
    lege = get_object_or_404(Lege, id=lege_id)
    LegeSalvata.objects.get_or_create(user=request.user, lege=lege)
    return redirect('legi_salvate')

@login_required
def legi_salvate(request):
    salvate = LegeSalvata.objects.filter(user=request.user)
    return render(request, 'salvate.html', {'salvate': salvate})

@login_required
def sterge_lege_salvata(request, lege_id):
    salvare = get_object_or_404(LegeSalvata, user=request.user, lege_id=lege_id)
    salvare.delete()
    return redirect('legi_salvate')

def utilizare(request):
    return render(request, 'utilizare.html')

def desprenoi(request):
    return render(request, 'desprenoi.html')