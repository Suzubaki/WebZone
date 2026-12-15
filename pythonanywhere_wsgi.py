# pythonanywhere_wsgi.py - Официальная точка входа WSGI для PythonAnywhere
import os
import sys

project_home = os.path.dirname(os.path.abspath(__file__))
if project_home not in sys.path:
    sys.path.insert(0, project_home)

os.chdir(project_home)

from app import app as application
