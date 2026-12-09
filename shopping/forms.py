from django import forms

from .models import Item

class ItemForm(forms.ModelForm):
    class Meta:
        model = Item
        fields = ["name", "quantity"]
        labels = {
            "name": "Produs",
            "quantity": "Cantitate",
        }
        widgets = {
            "name": forms.TextInput(attrs={"placeholder": "Ce trebuie cumparat?"}),
            "quantity": forms.NumberInput(attrs={"min": 1}),
        }

    def clean_quantity(self):
        quantity = self.cleaned_data["quantity"]
        if quantity < 1:
            raise forms.ValidationError("Cantitatea trebuie sa fie cel putin 1.")

        return quantity