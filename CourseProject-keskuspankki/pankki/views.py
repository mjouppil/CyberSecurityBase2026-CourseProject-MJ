from django.http import HttpResponse
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from .models import Account
from django.db.models import Q
import json


@login_required
def addView(request):
	if request.method == 'POST':
		iban = request.POST.get("iban")
		if iban:
			owner = request.user
			account = Account.objects.create(owner=owner, iban=iban, balance=0)
			account.save()
	return redirect('/')


@login_required
def homePageView(request):
	# Flawed code: Flaw A01
	# accounts = Account.objects.all()

	# Fix for flaw A01
	owner = request.user.id
	accounts = Account.objects.filter(owner=owner)

	context = {'accounts': accounts}
	return render(request, 'pages/index.html', context)
