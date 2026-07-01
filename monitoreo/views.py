from django.shortcuts import render

def inicio(request):

    diagnostico = ""
    alerta = ""

    if request.method == "POST":

        temp = float(request.POST["temperatura"])
        hum = float(request.POST["humedad"])
        tiempo = int(request.POST["tiempo"])
        color = int(request.POST["color"])

        if hum < 0 or hum > 100 or temp < -10 or temp > 50:

            diagnostico = "ERROR"

            alerta = "Datos fuera de rango."

        elif color >= 4:

            diagnostico = "MERMA (No Apto)"

            alerta = "ALERTA CRÍTICA: Lote perdido por pardeamiento."

        elif temp >= 22 and hum <= 60:

            diagnostico = "EN RIESGO"

            alerta = "ACCIÓN INMEDIATA: Activar ventilación/nebulizadores."

        else:

            diagnostico = "ÓPTIMO"

            alerta = "Condiciones estables."

    return render(request, "index.html", {
        "diagnostico": diagnostico,
        "alerta": alerta,
    })