from .models import Articles
from django.forms import ModelForm,TextInput,DateTimeInput,Textarea

class ArticlesForm(ModelForm):
    class Meta: 
        model = Articles
        fields = ['title', 'anons', 'full_text', 'date']
        widgets = {
            'title': TextInput(attrs={'class':'form-control mb-3','placeholder':'Заголовок статьи'}),
            'anons': TextInput(attrs={'class':'form-control mb-3','placeholder':'Анонс статьи'}),
            'full_text': Textarea(attrs={'class':'form-control mb-3','placeholder':'Текст статьи'}),
            'date': DateTimeInput(attrs={'class':'form-control mb-3','placeholder':'Дата публикации'})
        }