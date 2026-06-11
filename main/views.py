from django.urls import reverse_lazy
from django.views.generic import (
    ListView,
    DetailView,
    CreateView,
    DeleteView
)

from .models import Talaba


class TalabaListView(ListView):
    model = Talaba
    template_name = "talaba_list.html"
    context_object_name = "talabalar"


class TalabaDetailView(DetailView):
    model = Talaba
    template_name = "talaba_detail.html"
    context_object_name = "talaba"


class TalabaCreateView(CreateView):
    model = Talaba
    fields = ["ism", "familiya", "yosh", "kurs", "email"]
    template_name = "talaba_form.html"
    success_url = reverse_lazy("talaba-list")


class TalabaDeleteView(DeleteView):
    model = Talaba
    template_name = "talaba_delete.html"
    success_url = reverse_lazy("talaba-list")