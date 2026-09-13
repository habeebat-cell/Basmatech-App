from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from .models import ServiceRequest
from .forms import ServiceRequestForm, AppointmentConfirmForm


def is_staff_user(user):
    return user.is_staff


@login_required
def request_service(request):
    if request.method == 'POST':
        form = ServiceRequestForm(request.POST)
        if form.is_valid():
            service_request = form.save(commit=False)
            service_request.customer = request.user
            service_request.save()
            messages.success(request, 'Your service request has been submitted.')
            return redirect('customer_dashboard')
    else:
        form = ServiceRequestForm()

    return render(request, 'request_form.html', {'form': form})


@login_required
def customer_dashboard(request):
    requests_qs = ServiceRequest.objects.filter(customer=request.user).order_by('-date_created')
    context = {
        'requests': requests_qs,
        'total_count': requests_qs.count(),
        'active_count': requests_qs.exclude(status__in=['completed', 'declined', 'cancelled']).count(),
        'pending_count': requests_qs.filter(status='pending').count(),
        'completed_count': requests_qs.filter(status='completed').count(),
    }
    return render(request, 'customer_dashboard.html', context)


@login_required
def request_detail(request, request_id):
    service_request = get_object_or_404(ServiceRequest, id=request_id, customer=request.user)
    return render(request, 'request_detail.html', {'service_request': service_request})


@login_required
def cancel_request(request, request_id):
    service_request = get_object_or_404(ServiceRequest, id=request_id, customer=request.user)
    if service_request.status == 'pending':
        service_request.status = 'cancelled'
        service_request.save()
        messages.success(request, 'Your request has been cancelled.')
    else:
        messages.error(request, 'Only pending requests can be cancelled.')
    return redirect('customer_dashboard')


@user_passes_test(is_staff_user)
def admin_dashboard(request):
    requests_qs = ServiceRequest.objects.all().order_by('-date_created')

    status_filter = request.GET.get('status')
    urgency_filter = request.GET.get('urgency')
    search_query = request.GET.get('q')

    if status_filter:
        requests_qs = requests_qs.filter(status=status_filter)
    if urgency_filter:
        requests_qs = requests_qs.filter(urgency=urgency_filter)
    if search_query:
        requests_qs = requests_qs.filter(customer__username__icontains=search_query)

    context = {
        'requests': requests_qs,
        'total_count': ServiceRequest.objects.count(),
        'pending_count': ServiceRequest.objects.filter(status='pending').count(),
        'urgent_count': ServiceRequest.objects.filter(urgency='urgent').count(),
        'scheduled_count': ServiceRequest.objects.filter(status='scheduled').count(),
        'in_progress_count': ServiceRequest.objects.filter(status='in_progress').count(),
        'completed_count': ServiceRequest.objects.filter(status='completed').count(),
        'status_choices': ServiceRequest.STATUS_CHOICES,
    }
    return render(request, 'admin_dashboard.html', context)


@user_passes_test(is_staff_user)
def admin_request_detail(request, request_id):
    service_request = get_object_or_404(ServiceRequest, id=request_id)

    if request.method == 'POST':
        action = request.POST.get('action')

        if action == 'accept':
            service_request.status = 'accepted'
            service_request.save()
            messages.success(request, 'Request accepted.')

        elif action == 'decline':
            service_request.status = 'declined'
            service_request.save()
            messages.success(request, 'Request declined.')

        elif action == 'in_progress':
            service_request.status = 'in_progress'
            service_request.save()
            messages.success(request, 'Marked as in progress.')

        elif action == 'completed':
            service_request.status = 'completed'
            service_request.save()
            messages.success(request, 'Marked as completed.')

        elif action == 'add_note':
            service_request.admin_note = request.POST.get('admin_note', '')
            service_request.save()
            messages.success(request, 'Note added.')

        elif action == 'confirm_appointment':
            appt_form = AppointmentConfirmForm(request.POST, instance=service_request)
            if appt_form.is_valid():
                appt_form.save(commit=False)
                service_request.status = 'scheduled'
                appt_form.save()
                messages.success(request, 'Appointment confirmed.')

        return redirect('admin_request_detail', request_id=service_request.id)

    appt_form = AppointmentConfirmForm(instance=service_request)
    return render(request, 'admin_request_detail.html', {
        'service_request': service_request,
        'appt_form': appt_form,
    })