from django import forms
from .models import Poll, Option
from django.forms import inlineformset_factory


# form is maily using for the giving the extra validation in data
class PollForm(forms.ModelForm):
    class Meta:
        model = Poll
        fields = ['question', 'is_active', 'expiry_date']
        widgets = {
            'expiry_date': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
            'question': forms.TextInput(attrs={'placeholder': 'Enter poll question'}),
        }

        
class PollStatusForm(forms.ModelForm):
    class Meta:
        model = Poll
        fields = ['is_active', 'expiry_date']
        widgets = {
            'expiry_date': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
        }

class OptionForm(forms.ModelForm):
    class Meta:
        model = Option
        fields = ['text']
        widgets = {
            'text': forms.TextInput(attrs={'placeholder': 'Enter option text'}),
        }

OptionFormSet = inlineformset_factory(Poll, Option, form=OptionForm, extra=3, can_delete=True)
