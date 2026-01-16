from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json
from .models import Plantation, Monitoring
@csrf_exempt

def add_plantation(request):
    if request.method == "POST":
        data = json.loads(request.body)

        plantation = Plantation.objects.create(
            species=data["species"],
            count=data["count"],
            location=data["location"],
            plantation_date=data["plantation_date"],
            planted_by=data["planted_by"]
        )

        return JsonResponse({
            "message": "Plantation record added successfully",
            "id": plantation.id
        })

def list_plantations(request):
    plantations = Plantation.objects.all()

    data = []
    for p in plantations:
        data.append({
            "id": p.id,
            "species": p.species,
            "count": p.count,
            "location": p.location,
            "plantation_date": str(p.plantation_date),
            "planted_by": p.planted_by
        })

    return JsonResponse(data, safe=False)

@csrf_exempt
def add_monitoring(request):
    if request.method == "POST":
        data = json.loads(request.body)

        plantation = Plantation.objects.get(id=data["plantation_id"])

        Monitoring.objects.create(
            plantation=plantation,
            status=data["status"],
            height_cm=data["height_cm"],
            inspection_date=data["inspection_date"],
            remarks=data["remarks"]
        )

        return JsonResponse({
            "message": "Monitoring data added successfully"
        })

def add_plantation_form(request):
    message = ""

    if request.method == "POST":
        Plantation.objects.create(
            species=request.POST["species"],
            count=request.POST["count"],
            location=request.POST["location"],
            plantation_date=request.POST["plantation_date"],
            planted_by=request.POST["planted_by"]
        )
        message = "Tree plantation record saved successfully."

    return render(request, "add_plantation.html", {"message": message})


def view_plantations(request):
    plantations = Plantation.objects.all().order_by("-plantation_date")
    return render(request, "view_plantations.html", {"plantations": plantations})


def add_monitoring_form(request):
    message = ""

    if request.method == "POST":
        plantation = Plantation.objects.get(id=request.POST["plantation_id"])

        Monitoring.objects.create(
            plantation=plantation,
            status=request.POST["status"],
            height_cm=request.POST["height_cm"],
            inspection_date=request.POST["inspection_date"],
            remarks=request.POST["remarks"]
        )

        message = "Monitoring record added successfully."

    return render(request, "add_monitoring.html", {"message": message})

def view_monitoring(request):
    records = Monitoring.objects.select_related("plantation")
    return render(request, "view_monitoring.html", {"records": records})

def home(request):
    return render(request,"index.html")

