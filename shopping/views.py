from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_POST

from .forms import ItemForm
from .models import Item

def item_list(request):
    form = ItemForm()
    return render(request, "shopping/item_list.html", {"items": Item.objects.all(), "form": form})

@require_POST
def add_item(request):
    form = ItemForm(request.POST)
    if form.is_valid():
        form.save()
        return redirect("item_list")

    return render(request, "shopping/item_list.html", {"items": Item.objects.all(), "form": form})

@require_POST
def item_delete(request, pk):
    item = get_object_or_404(Item, pk)
    item.delete()

    return redirect("item_list")

def item_edit(request, pk):
    item = get_object_or_404(Item, pk=pk)
    form = ItemForm(request.POST, instance=item)

    if request.method == "POST":
        if form.is_valid():
            form.save()
            return redirect("item_list")

    return render(request, "shopping/item_edit.html", {"form": form, "item": item})

@require_POST
def item_toggle(request, pk):
    item = get_object_or_404(Item, pk=pk)
    item.bought = not item.bought
    item.save()

    return redirect("item_list")