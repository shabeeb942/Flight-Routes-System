from django.shortcuts import render
from .models import Airport
from .forms import AirportSearchForm, AirportCreateForm


def airport_route_view(request):
    # search form for selecting airport and direction
    form = AirportSearchForm(request.POST or None)

    # default value, in case no airport found
    last_airport = None

    # check form submitted and valid
    if form.is_valid():
        selected_airport = form.cleaned_data['airport']
        direction = form.cleaned_data['direction']

        # if user selects right direction
        if direction == 'right':
            # get airports after selected airport
            last_airport = Airport.objects.filter(
                position__gt=selected_airport.position
            ).order_by('position').last()

        # if user selects left direction
        else:
            # get airports before selected airport
            last_airport = Airport.objects.filter(
                position__lt=selected_airport.position
            ).order_by('position').first()

    # get all airports in correct route order
    airports = Airport.objects.order_by('position')

    # get highest duration value
    max_duration = Airport.objects.order_by('-duration').first().duration

    # get lowest duration value
    min_duration = Airport.objects.order_by('duration').first().duration

    # airports with highest duration
    longest_list = Airport.objects.filter(duration=max_duration)

    # airports with lowest duration
    shortest_list = Airport.objects.filter(duration=min_duration)

    # send data to template
    context = {
        "form": form,
        "last_airport": last_airport,
        "airports": airports,
        "longest_list": longest_list,
        "shortest_list": shortest_list,
        "max_duration": max_duration,
        "min_duration": min_duration,
    }

    return render(request, "route.html", context)


def add_airport(request):
    # form for adding airport
    form = AirportCreateForm(request.POST or None)

    # save airport if form is valid
    if form.is_valid():
        form.save()
        form = AirportCreateForm()  # clear form after save

    return render(request, "add_airport.html", {"form": form})
