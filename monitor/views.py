from django.shortcuts import render, redirect
from django.views.decorators.csrf import csrf_exempt
from .models import WaterLevel, Control
from django.http import HttpResponse, JsonResponse

@csrf_exempt
def update_level(request):
    """
    Endpoint NodeMCU posts water level and pump/auto status.
    Stores data in WaterLevel table.
    """
    if request.method == "POST":
        low = request.POST.get("low") == "1"
        middle = request.POST.get("middle") == "1"
        high = request.POST.get("high") == "1"
        pump = request.POST.get("pump") == "1"
        auto = request.POST.get("auto") == "1"
        WaterLevel.objects.create(
            low=low,
            middle=middle,
            high=high,
            pump=pump,
            auto=auto
        )
        return HttpResponse("OK")
    return HttpResponse(status=405)  # Method not allowed


def dashboard(request):
    """
    Render dashboard template with latest water level and control status.
    """
    latest = WaterLevel.objects.last()  # Latest status from NodeMCU
    control, _ = Control.objects.get_or_create(
        id=1, defaults={'pump': False, 'auto': True}
    )

    # For the web display, use NodeMCU-reported pump state if in auto mode
    pump_display = latest.pump if latest else False
    auto_display = control.auto

    return render(request, 'monitor/dashboard.html', {
        'data': latest,
        'control': control,
        'pump_display': pump_display,
        'auto_display': auto_display,
    })



@csrf_exempt
def set_command(request):
    """
    Handles button POSTs from the dashboard to change pump/auto.
    """
    if request.method == "POST":
        pump = request.POST.get("pump") == "1"
        auto = request.POST.get("auto") == "1"
        control, _ = Control.objects.get_or_create(id=1)
        control.pump = pump
        control.auto = auto
        control.save()
        # Return JSON if AJAX, otherwise redirect
        if request.headers.get('x-requested-with') == 'XMLHttpRequest':
            return JsonResponse({'pump': control.pump, 'auto': control.auto})
        return redirect('dashboard')
    return HttpResponse(status=405)


def command_view(request):
    """
    NodeMCU polls this endpoint to get current pump/auto command
    and latest water levels. Returns JSON.
    """
    control, _ = Control.objects.get_or_create(id=1, defaults={'pump': False, 'auto': True})
    latest = WaterLevel.objects.last()
    data = {
        "pump": control.pump,
        "auto": control.auto,
        "low": latest.low if latest else False,
        "middle": latest.middle if latest else False,
        "high": latest.high if latest else False,
    }
    return JsonResponse(data)

