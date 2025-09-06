
from django import forms
import pyfiglet

class AsciiArtForm(forms.Form):
    text_input = forms.CharField(label='Enter Text', max_length=200, widget=forms.TextInput(attrs={'class': 'form-control'}))
    font = forms.ChoiceField(label='Select Font', choices=[(font, font) for font in pyfiglet.FigletFont.getFonts()], widget=forms.Select(attrs={'class': 'form-control'}))
