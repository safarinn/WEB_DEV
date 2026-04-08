from django.shortcuts import render, redirect
from .models import Articles
from .forms import ArticlesForm
from django.views.generic import DetailView,UpdateView,DeleteView

def news(request):
    news=Articles.objects.all()
    return render (request,'news.html',{"news": news})


class NewsDetailView(DetailView):
    model = Articles
    template_name = 'news_detail.html'
    context_object_name = 'article'

class NewsUpdateView(UpdateView):
    model = Articles
    template_name = 'create.html'
      
    form_class =ArticlesForm
    
class NewsDeleteView(DeleteView):
    model = Articles
    template_name = 'news_delete.html'
    success_url = '/news/'
    


def create(request):
    error=''
    if request.method=='POST':
        form=ArticlesForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('news')
        else:
            error='Форма заполнена некорректно'
        


    form=ArticlesForm()
    data={
        'form': form,
        'error': error
    }

    return render(request,'create.html', data)


