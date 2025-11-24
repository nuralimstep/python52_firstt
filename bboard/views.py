from http.client import responses

from django.shortcuts import render
import requests
from django.http import HttpResponse
from django.template import loader

from bboard.models import Bb, Rubric
from django.http import JsonResponse

# Create your views here.
def index(request):
    # s = 'Список обновлений\r\n\r\n\r\n'
    #
    # for bb in Bb.objects.all():
    #     s+=bb.title + '\r\n\r\n' + bb.content + '\r\n\r\n'
    # template = loader.get_template('index.html')
    bbs = Bb.objects.all()
    rubrics = Rubric.objects.all()
    context = {'bbs': bbs, 'rubrics': rubrics}

    # return HttpResponse(template.render(context, requests))

    return render(request, 'index.html', context)



def by_rubric(request, rubric_id):
    bbs = Bb.objects.filter(rubric=rubric_id)
    rubrics = Rubric.objects.all()
    current_rubric = Rubric.objects.get(pk=rubric_id)
    context = {'bbs': bbs, 'rubrics':rubrics, 'current_rubric': current_rubric}

    return render(request, 'by_rubric.html', context)