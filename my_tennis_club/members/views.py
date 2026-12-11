from django.shortcuts import render
from django.http import HttpResponse

def members (request):
    return HttpResponse(" welcome to Hello World")