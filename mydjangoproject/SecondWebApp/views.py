from django.shortcuts import render
from datetime import date

def student_datas(request):
    result = date.today()
    details = {
        "count": 5,
        "date": "29-07-2025",
        "place": "chennai",
        "today": result  # Added a key for the result
    }
    return render(request, "SecondWebApp/studentTable.html", details)
