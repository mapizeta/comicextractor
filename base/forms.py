from django import forms

class SimpleForm(forms.Form):
    text = forms.CharField(
        label="Ingrese texto",
        max_length=100,
        widget=forms.TextInput(attrs={"class": "form-control", "placeholder": "Escriba algo..."})
    )
