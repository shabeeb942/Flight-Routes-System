from django import forms
from .models import Airport


# form used for searching airport route
class AirportSearchForm(forms.Form):
    # dropdown to select starting airport
    airport = forms.ModelChoiceField(
        queryset=Airport.objects.all(),
        widget=forms.Select(attrs={'class': 'form-select'})
    )

    # dropdown to select direction
    direction = forms.ChoiceField(
        choices=[('left', 'Left'), ('right', 'Right')],
        widget=forms.Select(attrs={'class': 'form-select'})
    )


# form used for adding new airport (create)
class AirportCreateForm(forms.ModelForm):
    class Meta:
        model = Airport
        # fields required to create airport route
        fields = ['airport_code', 'position', 'duration']

        # simple bootstrap styling
        widgets = {
            'airport_code': forms.TextInput(attrs={'class': 'form-control'}),
            'position': forms.NumberInput(attrs={'class': 'form-control'}),
            'duration': forms.NumberInput(attrs={'class': 'form-control'}),
        }
