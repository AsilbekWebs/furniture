from products.models import Furniture
from products.forms import FurnitureForm
from django.views.generic import ListView, CreateView, DeleteView, DetailView, UpdateView
from django.urls import reverse_lazy

# Create your views here.

class FurnitureList(ListView):
    queryset = Furniture.objects.all().order_by('-id')
    template_name = 'furniture_list.html'
    context_object_name = 'furniture'


class FurnitureCreated(CreateView):
    queryset = Furniture.objects.all()
    template_name = 'furniture_created.html'
    form_class = FurnitureForm
    success_url = reverse_lazy('furniture-list')


class FurnitureDetail(DetailView):
    queryset = Furniture.objects.all()
    template_name = 'furniture_detail.html'


class FurnitureUpdate(UpdateView):
    model = Furniture
    form_class = FurnitureForm
    template_name = 'furniture_update.html'

    def get_success_url(self):
        return reverse_lazy('furniture-detail', kwargs={'pk': self.object.pk})


class FurnitureDelete(DeleteView):
    model = Furniture
    template_name = 'furniture_delete.html'
    success_url = reverse_lazy('furniture-list')
