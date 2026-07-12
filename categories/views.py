from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404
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
@login_required
def update_category(request, pk):

    category = get_object_or_404(

        Category,

        pk=pk,

        user=request.user

    )

    if request.method == "POST":

        form = CategoryForm(

            request.POST,

            instance=category

        )

        if form.is_valid():

            form.save()

            return redirect("category_list")

    else:

        form = CategoryForm(instance=category)

    return render(

        request,

        "categories/category_form.html",

        {

            "form": form,

            "editing": True

        }

    )
@login_required
def delete_category(request, pk):

    category = get_object_or_404(

        Category,

        pk=pk,

        user=request.user

    )

    if request.method == "POST":

        category.delete()

        return redirect("category_list")

    return render(

        request,

        "categories/category_confirm_delete.html",

        {

            "category": category

        }

    )