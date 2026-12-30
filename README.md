# Django Polls App (DRF + SimpleJWT)

Started with the official Django Polls tutorial and added Django REST Framework (DRF) with SimpleJWT authentication. Tested all endpoints using Postman and curl.

## What's included
- Django polls app (`Question` and `Choice` models, admin, templates, static files)
- Basic tests in `polls/tests.py`
- REST API endpoints with DRF (`serializers.py`, `api_views.py`)
- JWT login and refresh token setup using SimpleJWT
- Permission classes (`AllowAny`, `IsAuthenticated`, `IsAuthenticatedOrReadOnly`)
- tested apis of jwt by using postman 

     #### How to Run ****

1) python3 -m venv .venv
   source .venv/bin/activate

2) pip install django djangorestframework djangorestframework-simplejwt

3) python manage.py migrate

4) python manage.py createsuperuser

5) python manage.py runserver
