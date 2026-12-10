from django.shortcuts import render, redirect
from django.views.decorators.http import require_POST
from .models import Cat, Bread
from .forms import CatForm, BreadForm
# Create your views here.
#make a view function

def homepage(request):
    return render(request, 'homepage.html', {
    })

def about(request):
    return render(request, 'about.html')

def cat_list(request):
    cats = Cat.objects.all()
    return render(request, 'cat_list.html', {
        'cats': cats,
    })

def cat_detail(request, id):
    cat = Cat.objects.get(id=id)
    return render(request, 'cat_detail.html', {
        'cat': cat,
    })

def update_cat(request, id):
    cat = Cat.objects.get(id=id)
    if request.method == 'POST':
        form = CatForm(request.POST, instance=cat)
        if form.is_valid(): 
            cat = form.save() 
            return redirect('/cats/')
    form = CatForm(instance=cat) 
    return render(request,'cat_form.html', {'form':form})


@require_POST
def delete_cat(_request, id):
    cat = Cat.objects.get(id = id)
    cat.delete()
    return redirect('/cats/')


from django.views.generic import CreateView, ListView, DetailView, UpdateView, DeleteView

class CatCreateView(CreateView):
    model = Cat
    template_name = 'cat_form.html'
    form_class= CatForm
    success_url='/cats/'

class BreadCreateView(CreateView):
    model = Bread
    template_name = 'bread_form.html'
    form_class = BreadForm
    success_url = '/breads/'

class BreadListView(ListView):
    model=Bread
    template_name='bread_list.html'
    context_object_name = 'breads'

class BreadDetailView(DetailView):
    model = Bread
    template_name = 'bread_detail.html'
    context_object_name = 'bread'
    pk_url_kwarg = 'id'



class BreadUpdateView(UpdateView):
    model = Bread
    template_name = 'bread_form.html'
    form_class = BreadForm
    success_url = "/breads/"
    pk_url_kwarg = 'id' #change the dynamic url in the urls.py

class BreadDeleteView(DeleteView):
    model= Bread
    template_name = 'bread_confirm_delete.html'
    success_url='/breads/'
    pk_url_kwarg='id'

from django.contrib.auth.forms import UserCreationForm


class SignUpView(CreateView):
    template_name = "registration/signup.html"
    form_class = UserCreationForm
    success_url = "/auth/login/"  # or your home 