# Django Project

- create a folder to work on
- create a virutal environment: **python -m venv venv**
- activate the venv: 

    - Win: **.\venv\Scripts\activate**
    - MacOS: **source venv/bin/activate**

- install the dependencies: **pip install django**
- save installed dependencies onto a txt file: **pip freeze > requirements.txt**
- create the main django folder: **django-admin startproject NAME_OF_FOLDER .**
- create a templates folder (to store the htmls) at the root level of the project
- create a static folder with subfolders called css, img and js
- create a **.gitignore** file to not upload pycache file and the venv

### Django commands
All django commands always starts with **python manage.py** and then it's followed by the subcommand
- **startapp APP_NAME** -> help us to create django applications (APP_NAME you can change it for any other name)
- **runserver** -> to run the project

### Jinja Tags
All jinja tags starts and ends with {% %} EXCEPT for expressing variables that it {{ VAR_NAME }}
- **{% block NAME %}{% endblock NAME %}** -> makes reference to a space in a blueprint
- **{% load static %}** -> help us to reach staticfiles
- **{% url 'INTERNAL_NAME' %}** -> redirect the user to a different view
- **{% include 'FILENAME' %}** -> include the content from a different file
- **{% extends 'FILENAME' %}** -> apply the structure from a different file