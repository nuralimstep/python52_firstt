import json

from django.shortcuts import render
from django.http import HttpResponse
from django.template import loader
import requests

# from bboard.models import Bb
from .models import User, Geo, Address, Company

# Create your views here.
# def index(requests):
#     # s = 'Список обновлений\r\n\r\n\r\n'
#     #
#     # for bb in Bb.objects.all():
#     #     s+=bb.title + '\r\n\r\n' + bb.content + '\r\n\r\n'
#     # template = loader.get_template('index.html')
#     bbs = Bb.objects.all()
#     context = {'bbs': bbs}
#
#     # return HttpResponse(template.render(context, requests))
#
#     return render(requests, 'index.html', context)



import os
import json
from django.shortcuts import render
from django.conf import settings
from .models import User

def index2(request):
    """
    Вывод данных пользователей из JSON
    """
    # Чтение JSON файла
    json_file_path = os.path.join(settings.BASE_DIR, 'bboard', 'templates', 'data.json')
    with open(json_file_path, encoding='utf-8') as f:
        info = json.load(f)

    return render(request, 'index2.html', {'data': info})
