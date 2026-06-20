from django.shortcuts import render, redirect, get_object_or_404
from .models import Product


def product_list(request):
    products = Product.objects.all()
    return render(request, 'product/list.html', {'products': products})


def product_detail(request, id):
    product = get_object_or_404(Product, id=id)
    return render(request, 'product/detail.html', {'product': product})


def product_create(request):
    if request.method == "POST":
        name = request.POST['name']
        price = request.POST['price']
        description = request.POST['description']
        category_id = request.POST['category']

        Product.objects.create(
            name=name,
            price=price,
            description=description,
            category_id=category_id
        )
        return redirect('product_list')

    return render(request, 'product/create.html')


def product_update(request, id):
    product = get_object_or_404(Product, id=id)

    if request.method == "POST":
        product.name = request.POST['name']
        product.price = request.POST['price']
        product.description = request.POST['description']
        product.save()
        return redirect('product_list')

    return render(request, 'product/update.html', {'product': product})


def product_delete(request, id):
    product = get_object_or_404(Product, id=id)

    if request.method == "POST":
        product.delete()
        return redirect('product_list')

    return render(request, 'product/delete.html', {'product': product})