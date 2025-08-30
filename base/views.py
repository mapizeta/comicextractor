from django.views.generic.edit import FormView
from django.views.generic import TemplateView
from .forms import SimpleForm
from django.conf import settings
import os
from comicextractor.utils import ComicDownloader

class SimpleFormView(FormView):
    template_name = "simple_form.html"
    form_class = SimpleForm
    success_url = "/comic_cbr/"

    def form_valid(self, form):
        url = form.cleaned_data["text"]

        comic = ComicDownloader(url)
        print(comic.comic_name)
        
        comic.create_cbr()
        
        return super().form_valid(form)

class CbrFormView(TemplateView):
    template_name = "success.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
    
        filename = "documento.txt"
        context["file_url"] = os.path.join(settings.MEDIA_URL, filename)
        return context