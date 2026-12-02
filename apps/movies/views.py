from django.contrib.auth.decorators import login_required
from django.http import Http404
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from .models import Movies, Categories
from .forms import MoviesForm, LoginForm

def log_in(request):
    form = LoginForm(request.POST or None)
    context = {'message': None, 'form': form}
    if request.POST and form.is_valid():
        user = authenticate(**form.cleaned_data)
        if user is not None:
            if user.is_active:
                login(request, user)
                return redirect('movies:home')
            else:
                context['message'] = 'El usuario administrador ha sido desactivado'
        else:
            context['message'] = 'Usuario o contraseña incorrecta'
    return render(request, 'movies/login.html', context)

@login_required
def log_out(request):
    logout(request)
    return redirect('movies:log-in')

@login_required
def movie_list(request):
    movies = Movies.objects.all()
    return render(request, 'movies/index.html', {'movies': movies})

@login_required
def movie_detail(request, pk):
    try:
        m = Movies.objects.get(pk=pk)
    except Movies.DoesNotExist:
        raise Http404("El registro del paseador solicitado no existe")
    return render(request, 'movies/detail.html', {'movie': m})

@login_required
def movie_create(request, **kwargs):
    form = MoviesForm(request.POST or None, request.FILES or None)
    if request.POST and form.is_valid():
        form.save()
        return redirect('movies:home')
    return render(request, 'movies/form.html', {'form': form})

@login_required
def movie_update(request, **kwargs):
    movie = Movies.objects.get(pk=kwargs.get('pk'))
    form = MoviesForm(request.POST or None, request.FILES or None, instance=movie)
    if request.POST and form.is_valid():
        form.save()
        return redirect('movies:home')
    return render(request, 'movies/form.html', {'form': form})

@login_required
def movie_delete(request, **kwargs):
    movie = Movies.objects.get(pk=kwargs.get('pk'))
    movie.delete()
    return redirect('movies:home')

@login_required
def category_list(request):
    categories = Categories.objects.all()
    return render(request, 'movies/category/category_list.html', {'categories': categories})