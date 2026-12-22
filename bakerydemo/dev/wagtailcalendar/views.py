import calendar

from django.shortcuts import render
from django.utils import timezone


def year_calendar(request):
    today = timezone.localdate()
    return render(
        request,
        "wagtailcalendar/calendar.html",
        {
            "current_year": today.year,
            "calendar_html": calendar.HTMLCalendar().formatyear(today.year),
        },
    )


def month_calendar(request):
    today = timezone.localdate()
    return render(
        request,
        "wagtailcalendar/calendar.html",
        {
            "current_year": today.year,
            "calendar_html": calendar.HTMLCalendar().formatmonth(
                today.year, today.month
            ),
        },
    )
