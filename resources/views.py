from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required, user_passes_test
from .models import CampusBlock, Classroom, BookingRequest
from .forms import BookingForm

def block_list(request):
    blocks = CampusBlock.objects.all()
    return render(request, 'resources/block_list.html', {'blocks': blocks})

def block_detail(request, pk):
    block = get_object_or_404(CampusBlock, pk=pk)
    return render(request, 'resources/block_detail.html', {'block': block})

def classroom_list(request):
    classrooms = Classroom.objects.all()
    return render(request, 'resources/classroom_list.html', {'classrooms': classrooms})

@login_required
def booking_request(request):
    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            booking = form.save(commit=False)
            booking.user = request.user
            booking.save()
            return redirect('resources:my_bookings')
    else:
        form = BookingForm()
    return render(request, 'resources/booking_form.html', {'form': form})

@login_required
def my_bookings(request):
    bookings = BookingRequest.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'resources/my_bookings.html', {'bookings': bookings})

@user_passes_test(lambda u: u.is_staff or u.groups.filter(name='Faculty').exists())
def manage_bookings(request):
    bookings = BookingRequest.objects.all().order_by('-created_at')
    if request.method == 'POST':
        booking_id = request.POST.get('booking_id')
        action = request.POST.get('action')
        booking = get_object_or_404(BookingRequest, id=booking_id)
        if action == 'approve':
            booking.status = 'Approved'
        elif action == 'reject':
            booking.status = 'Rejected'
        booking.save()
        return redirect('resources:manage_bookings')
    return render(request, 'resources/manage_bookings.html', {'bookings': bookings})
