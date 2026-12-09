from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_POST

from .models import Item

def item_list(request):
    items = Item.objects.all()
    return render(request, "shopping/item_list.html", {"items": items})

@require_POST
def add_item(request):
    name = request.POST.get("name", "").strip()
    quantity = request.POST.get("quantity", "1")

    if name:
        Item.objects.create(name=name, quantity=int(quantity))

    return redirect("item_list")

@require_POST
def item_delete(request, pk):
    item = get_object_or_404(Item, pk=pk)
    item.delete()

    return redirect("item_list")

@require_POST
def item_toggle(request, pk):
    item = get_object_or_404(Item, pk=pk)
    item.bought = not item.bought
    item.save()

    return redirect("item_list")