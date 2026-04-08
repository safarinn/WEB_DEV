from django.db import models

class Articles(models.Model):
    title= models.CharField('Заголовок статьи', max_length=250,default='')
    anons=models.CharField('Анонс', max_length=250,default='')
    full_text=models.TextField('Текст статьи')
    date=models.DateTimeField('Дата публикации')

    def __str__(self):
        return self.title
    


    def get_absolute_url(self):
        return f'/news/{self.id}'
    

    
    class Meta:
        verbose_name='Статья'
        verbose_name_plural='Статьи'