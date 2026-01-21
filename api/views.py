from django.http import JsonResponse, HttpResponse

def health(request):
    return JsonResponse({"status":"ok"})

def home(request):
    return HttpResponse("Welcome! Server is running ✅")