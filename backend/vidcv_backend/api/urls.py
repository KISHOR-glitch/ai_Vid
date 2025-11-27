from django.urls import path
from .views import test, upload_resume, generate_script_api

urlpatterns = [
    path('test/', test),
    path('upload-resume/', upload_resume),
    path('generate-script/', generate_script_api),
]
