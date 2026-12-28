from django import forms

from .models import HelpRequest


class HelpRequestForm(forms.ModelForm):
    latitude = forms.DecimalField(label="Широта", min_value=-90, max_value=90, decimal_places=6)
    longitude = forms.DecimalField(label="Довгота", min_value=-180, max_value=180, decimal_places=6)

    class Meta:
        model = HelpRequest
        fields = ["full_name", "phone", "latitude", "longitude", "description"]
        labels = {"full_name": "ПІБ", "phone": "Телефон", "description": "Що сталося?"}