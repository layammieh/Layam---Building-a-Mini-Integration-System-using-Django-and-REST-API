import requests
from rest_framework.decorators import api_view
from rest_framework.response import Response

@api_view(['GET'])
def student_summary(request, student_id):
    student = requests.get(f"http://127.0.0.1:8000/api/students/{student_id}/").json()
    library = requests.get(f"http://127.0.0.1:8000/api/library/?student_id={student_id}").json()
    payments = requests.get(f"http://127.0.0.1:8000/api/payments/?student_id={student_id}").json()

    return Response({
        "student_profile": student,
        "library_status": library,
        "payment_records": payments
    })
