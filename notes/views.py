from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render

from .forms import NoteForm
from .models import Note


# @login_required
def note_list_view(request):
    # notes = Note.objects.all().order_by("-created_at")
    if not request.user.is_authenticated:
        return render(request, "notes/note_list.html")

    notes = Note.objects.filter(user=request.user).order_by("-created_at")
    search = request.GET.get("search")

    if search:
        notes = notes.filter(Q(title__icontains=search) | Q(content__icontains=search))

    return render(request, "notes/note_list.html", {"notes": notes})


# @login_required
# def note_add_view(request):
#     if request.method == "POST":
#         title = request.POST.get("title")
#         content = request.POST.get("content")
#         # Note.objects.create(title=title, content=content)
#         Note.objects.create(title=title, content=content, user=request.user)
#         return redirect("note_list")

#     return render(request, "notes/note_add.html")


@login_required
def note_add_view(request):
    if request.method == "POST":
        form = NoteForm(request.POST)
        if form.is_valid():
            note = form.save(commit=False)
            note.user = request.user
            note.save()
            return redirect("note_list")
    else:
        form = NoteForm()

    return render(request, "notes/note_add.html", {"form": form})


@login_required
def note_update_view(request, note_id):
    # note = get_object_or_404(Note, id=note_id)
    note = get_object_or_404(Note, id=note_id, user=request.user)
    # note = Note.objects.get(id=note_id)
    if request.method == "POST":
        note.title = request.POST.get("title")
        note.content = request.POST.get("content")
        note.save()
        return redirect("note_list")

    return render(request, "notes/note_edit.html", {"note": note})


# @login_required
# def note_update_view(request, note_id):
#     note = get_object_or_404(Note, id=note_id, user=request.user)

#     if request.method == "POST":
#         form = NoteForm(request.POST, instance=note)
#         if form.is_valid():
#             form.save()
#             return redirect("note_list")
#     else:
#         form = NoteForm(instance=note)

#     return render(request, "notes/note_edit.html", {"form": form, "note": note})


@login_required
def note_delete(request, note_id):
    # note = get_object_or_404(Note, id=note_id)
    note = get_object_or_404(Note, id=note_id, user=request.user)
    if request.method == "POST":
        note.delete()
        return redirect("note_list")

    return redirect("note_list")
