from django.urls import path, reverse
from wagtail import hooks
from wagtail.admin.menu import Menu, MenuItem, SubmenuMenuItem

from .views import month_calendar, year_calendar


@hooks.register("register_admin_urls")
def register_calendar_urls():
    return [
        path("calendar/", year_calendar, name="calendar"),
        path("calendar/month/", month_calendar, name="calendar-month"),
    ]


@hooks.register("register_admin_menu_item")
def register_calendar_menu_item():
    submenu = Menu(
        items=[
            MenuItem("Current year", reverse("calendar"), icon_name="date"),
            MenuItem("Current month", reverse("calendar-month"), icon_name="date"),
        ]
    )
    return SubmenuMenuItem("Calendar", submenu, icon_name="date")
