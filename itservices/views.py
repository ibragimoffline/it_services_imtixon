from django.shortcuts import render, get_object_or_404, redirect
from .models import Category, Service
from .forms import CategoryForm, ServiceForm


def home(request):
    categories = Category.objects.all().order_by('-created_at')
    services = Service.objects.select_related('category').all().order_by('-created_at')
    return render(request, 'itservices/home.html', {
        'categories': categories,
        'services': services
    })


def about(request):
    return render(request, 'itservices/about.html')


def category_services(request, category_id):
    category = get_object_or_404(Category, id=category_id)
    services = category.services.all().order_by('-created_at')
    return render(request, 'itservices/category_services.html', {
        'category': category,
        'services': services
    })


def category_list(request):
    categories = Category.objects.all().order_by('-created_at')
    return render(request, 'itservices/category_list.html', {'categories': categories})


def category_create(request):
    if request.method == 'POST':
        form = CategoryForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('category_list')
    else:
        form = CategoryForm()
    return render(request, 'itservices/category_form.html', {'form': form})


def category_update(request, pk):
    category = get_object_or_404(Category, pk=pk)
    if request.method == 'POST':
        form = CategoryForm(request.POST, instance=category)
        if form.is_valid():
            form.save()
            return redirect('category_list')
    else:
        form = CategoryForm(instance=category)
    return render(request, 'itservices/category_form.html', {'form': form})


def category_delete(request, pk):
    category = get_object_or_404(Category, pk=pk)
    if request.method == 'POST':
        category.delete()
        return redirect('category_list')
    return render(request, 'itservices/category_delete.html', {'category': category})


def service_list(request):
    services = Service.objects.select_related('category').all().order_by('-created_at')
    return render(request, 'itservices/service_list.html', {'services': services})


def service_detail(request, pk):
    service = get_object_or_404(Service.objects.select_related('category'), pk=pk)
    return render(request, 'itservices/service_detail.html', {'service': service})


def service_create(request):
    if request.method == 'POST':
        form = ServiceForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('service_list')
    else:
        form = ServiceForm()
    return render(request, 'itservices/service_form.html', {'form': form})


def service_update(request, pk):
    service = get_object_or_404(Service, pk=pk)
    if request.method == 'POST':
        form = ServiceForm(request.POST, instance=service)
        if form.is_valid():
            form.save()
            return redirect('service_detail', pk=service.pk)
    else:
        form = ServiceForm(instance=service)
    return render(request, 'itservices/service_form.html', {'form': form})


def service_delete(request, pk):
    service = get_object_or_404(Service, pk=pk)
    if request.method == 'POST':
        service.delete()
        return redirect('service_list')
    return render(request, 'itservices/service_delete.html', {'service': service})