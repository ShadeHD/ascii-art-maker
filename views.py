from django.shortcuts import render
from .forms import AsciiArtForm
import pyfiglet



def generate_ascii_art(request):
    ascii_art = None
    form = AsciiArtForm()

    if request.method == 'POST':
        form = AsciiArtForm(request.POST)
        if form.is_valid():
            text_input = form.cleaned_data['text_input']
            font = form.cleaned_data['font']
            
            fig = pyfiglet.Figlet(font=font)
            ascii_art = fig.renderText(text_input)
            
    return render(request, 'ascii_generator/index.html', {'form': form, 'ascii_art': ascii_art})
