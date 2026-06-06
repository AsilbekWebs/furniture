from django.shortcuts import render, redirect
from .models import Furniture
from .forms import FurnitureForm

def Furniture_list(request):
    query = request.GET.get('q', '')
    furniture = Furniture.objects.all()
    if query:
        furniture = furniture.filter(title__icontains=query) # name emas, title qilindi
    context = {'furniture': furniture, 'query': query}
    return render(request, 'furniture_list.html', context) # Rasmdagi fayl nomiga moslandi

def Furniture_created(request):
    if request.method == 'POST':
        form = FurnitureForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('list')
    else:
        form = FurnitureForm()
    context = {'form': form}
    return render(request, 'furniture_created.html', context)

def Furniture_detail(request, pk):
    furniture = Furniture.objects.filter(pk=pk).first()
    context = {'furniture': furniture}
    return render(request, 'furniture_detail.html', context)

def Furniture_update(request, pk):
    furniture = Furniture.objects.filter(pk=pk).first()
    if request.method == 'POST':
        form = FurnitureForm(request.POST, request.FILES, instance=furniture)
        if form.is_valid():
            form.save()
            return redirect('detail', pk=furniture.pk)
    else:
        form = FurnitureForm(instance=furniture)
    context = {'form': form, 'furniture': furniture}
    return render(request, 'furniture_update.html', context)

def Furniture_delete(request, pk):
    furniture = Furniture.objects.filter(pk=pk).first()
    if request.method == 'POST':
        furniture.delete()
        return redirect('list')
    context = {'furniture': furniture}
    return render(request, 'furniture_delete.html', context)

