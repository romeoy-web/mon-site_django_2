# django-hello/django-hello/README.md

# Django Hello Project

This is a simple Django project that displays a web page with the message: "Bonjour, le monde de Django !".

## Project Structure

```
django-hello
├── manage.py
├── django_hello
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── hello
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── migrations
│   │   └── __init__.py
│   ├── models.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
├── templates
│   └── hello
│       └── index.html
├── requirements.txt
└── README.md
```

## Setup Instructions

1. Install Django if you haven't already:
   ```
   pip install django
   ```

2. Create a new Django project:
   ```
   django-admin startproject django_hello
   ```

3. Navigate into the project directory:
   ```
   cd django_hello
   ```

4. Create a new Django app called `hello`:
   ```
   python manage.py startapp hello
   ```

5. Update `django_hello/settings.py` to include the `hello` app:
   Add `'hello',` to the `INSTALLED_APPS` list.

6. Create the `templates/hello/index.html` file with the following content:
   ```
   <!DOCTYPE html>
   <html>
   <head>
       <title>Hello Django</title>
   </head>
   <body>
       <h1>Bonjour, le monde de Django !</h1>
   </body>
   </html>
   ```

7. Update `hello/views.py` to create a view that renders the template:
   ```
   from django.shortcuts import render

   def index(request):
       return render(request, 'hello/index.html')
   ```

8. Update `hello/urls.py` to define the URL for the view:
   ```
   from django.urls import path
   from .views import index

   urlpatterns = [
       path('', index, name='index'),
   ]
   ```

9. Include the `hello` app's URLs in the main `django_hello/urls.py`:
   ```
   from django.contrib import admin
   from django.urls import path, include

   urlpatterns = [
       path('admin/', admin.site.urls),
       path('', include('hello.urls')),
   ]
   ```

10. Run the development server:
    ```
    python manage.py runserver
    ```

11. Open a web browser and go to `http://127.0.0.1:8000/` to see the message "Bonjour, le monde de Django !".