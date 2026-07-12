from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required

from .models import Category
from .forms import CategoryForm

@login_required
def category_list(request):

    categories = Category.objects.filter(
        user=request.user
    )

    return render(
    request,
    'categories/category_list.html',
    {
        'categories': categories
    }
)

@login_required
def create_category(request):

    if request.method=="POST":

        form=CategoryForm(request.POST)

        if form.is_valid():

            category=form.save(commit=False)

            category.user=request.user

            category.save()

            return redirect('category_list')

    else:

        form=CategoryForm()

    return render(
    request,
    'categories/category_form.html',
    {
        'form': form
    }
)