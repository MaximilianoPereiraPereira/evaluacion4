from django.shortcuts import render
from rest_framework.response import response
from rest_framework.decorators import api_view
from rest_framework import status
from .models import *
from .serializers import *

# Create your views here.