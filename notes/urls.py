from django.urls import path

from .views import note_add_view, note_delete, note_list_view, note_update_view

urlpatterns = [
    path("", note_list_view, name="note_list"),
    path("add/", note_add_view, name="note_add"),
    path("<int:note_id>/edit/", note_update_view, name="note_edit"),
    path("<int:note_id>/delete/", note_delete, name="note_delete"),
]
