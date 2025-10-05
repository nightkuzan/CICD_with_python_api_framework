# Django CRUD Example

Run the following commands to set up the Django project:

```
django-admin startproject crudproject .
cd crudproject
python manage.py startapp items
```

Then, add the following code to the respective files:

## models.py
```
from django.db import models

class Item(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True, null=True)
```

## views.py
```
from django.shortcuts import get_object_or_404
from django.http import JsonResponse
from .models import Item
from django.views.decorators.csrf import csrf_exempt
import json

@csrf_exempt
def item_list(request):
    if request.method == 'GET':
        items = list(Item.objects.values())
        return JsonResponse(items, safe=False)
    elif request.method == 'POST':
        data = json.loads(request.body)
        item = Item.objects.create(**data)
        return JsonResponse({'id': item.id, 'name': item.name, 'description': item.description})

@csrf_exempt
def item_detail(request, pk):
    item = get_object_or_404(Item, pk=pk)
    if request.method == 'GET':
        return JsonResponse({'id': item.id, 'name': item.name, 'description': item.description})
    elif request.method == 'PUT':
        data = json.loads(request.body)
        item.name = data.get('name', item.name)
        item.description = data.get('description', item.description)
        item.save()
        return JsonResponse({'id': item.id, 'name': item.name, 'description': item.description})
    elif request.method == 'DELETE':
        item.delete()
        return JsonResponse({'ok': True})
```

## urls.py
```
from django.urls import path
from . import views

urlpatterns = [
    path('items/', views.item_list),
    path('items/<int:pk>/', views.item_detail),
]
```

Add the app to `INSTALLED_APPS` and include the URLs in the main `urls.py`.
