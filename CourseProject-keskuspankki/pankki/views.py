from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from .models import PaymentReferenceNumber


def payment_reference_number(ref_input):
	weights = (7, 3, 1)
	total = sum(int(digit) * weights[index % 3] for index, digit in enumerate(reversed(ref_input)))
	check_digit = (-total) % 10
	reference = f"{ref_input}{check_digit}".lstrip("0") or "0"

	first_group_size = len(reference) % 5 or 5
	groups = [reference[:first_group_size]]
	for start in range(first_group_size, len(reference), 5):
		groups.append(reference[start:start + 5])

	ref_output = " ".join(groups)
	return ref_output


@login_required
def addView(request):
	if request.method == 'POST':
		ref_input = request.POST.get("ref_input")
		if ref_input:
			ref_number = payment_reference_number(ref_input)
			owner = request.user
			account = PaymentReferenceNumber.objects.create(owner=owner, reference_number=ref_number)
			account.save()
	return redirect('/')


@login_required
def homePageView(request):
	# Flawed code: Flaw A01
	# reference_numbers = PaymentReferenceNumber.objects.all()

	# Fix for flaw A01
	owner = request.user.id
	reference_numbers = PaymentReferenceNumber.objects.filter(owner=owner)

	context = {'reference_numbers': reference_numbers}
	return render(request, 'pages/index.html', context)
