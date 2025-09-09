from django.shortcuts import render

# def hotelproj(request):
#     return render(request, 'hotelproj.html')
def srshotel(request):
    return render(request, 'srshotel.html')
def bookingroom(request):
    room = request.GET.get("room", "")
    if request.method == "POST":
        name = request.POST.get("name")
        checkin = request.POST.get("checkin")
        checkout = request.POST.get("checkout")
        num_rooms = request.POST.get("num_rooms")
        room = request.POST.get("room")

        return render(request, "confirmbooking.html", {
            "room": room,
            "name": name,
            "checkin": checkin,
            "checkout": checkout,
            "num_rooms": num_rooms,
        })

    return render(request, "bookingroom.html", {"room": room})


def confirmbooking(request):
    if request.method == "POST":
        name = request.POST.get("name")
        checkin = request.POST.get("checkin")
        checkout = request.POST.get("checkout")
        num_rooms = request.POST.get("num_rooms")
        room = request.POST.get("room")

        return render(request, "confirmbooking.html", {
            "name": name,
            "checkin": checkin,
            "checkout": checkout,
            "num_rooms": num_rooms,
            "room": room
        })
    return render(request, "confirmbooking.html")
def payment(request):
    if request.method == "POST":
        if "card_number" not in request.POST:
            return render(request, "payment.html", {
                "name": request.POST.get("name"),
                "room": request.POST.get("room"),
                "checkin": request.POST.get("checkin"),
                "checkout": request.POST.get("checkout"),
                "num_rooms": request.POST.get("num_rooms"),
            })
        else:
            # Final Payment submission
            name = request.POST.get("name")
            room = request.POST.get("room")
            checkin = request.POST.get("checkin")
            checkout = request.POST.get("checkout")
            num_rooms = request.POST.get("num_rooms")

            return render(request, "success.html", {
                "name": name,
                "room": room,
                "checkin": checkin,
                "checkout": checkout,
                "num_rooms": num_rooms,
            })

    return render(request, "payment.html")
def success(request):
    if request.method == "POST":
        name = request.POST.get("name")
        room = request.POST.get("room")
        checkin = request.POST.get("checkin")
        checkout = request.POST.get("checkout")
        num_rooms = request.POST.get("num_rooms")

        return render(request, "success.html", {
            "name": name,
            "room": room,
            "checkin": checkin,
            "checkout": checkout,
            "num_rooms": num_rooms,
        })
    else:
        return render(request, "payment.html")
