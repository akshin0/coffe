from django.contrib import admin
from core.models import *

admin.site.register([ News,Blog,Location,Menu_category,Product,Item])
# Register your models h