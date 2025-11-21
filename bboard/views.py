from django.shortcuts import render
from django.http import HttpResponse
from django.template import loader

from bboard.models import Bb

# Create your views here.
def index(requests):
    # s = 'Список обновлений\r\n\r\n\r\n'
    #
    # for bb in Bb.objects.all():
    #     s+=bb.title + '\r\n\r\n' + bb.content + '\r\n\r\n'
    # template = loader.get_template('index.html')
    bbs = Bb.objects.all()
    context = {'bbs': bbs}

    # return HttpResponse(template.render(context, requests))

    return render(requests, 'index.html', context)