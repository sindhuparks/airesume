"""
URL configuration for core project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from home.views import *

urlpatterns = [
    
    path('', home, name = 'home'), 
    path('templates/',templates, name='templates'),
    path('aichat/', aichat, name='aichat'),
    path("api/chat/", ai_chat, name="api_chat"),
    path('contact/', contact, name='contact'),
    path('login/', login, name='login'),
    
    path('resumetype1/',resumetype1, name='resumetype1'),
    path('resume/', gen_resume, name = 'resume'),
    
    path('resumetype2/',resumetype2, name='resumetype2'),
    path('resume1/', gen_resume1, name = 'resume1'),
    
    path('resumetype3/',resumetype3, name='resumetype3'),
    path('resume2/', gen_resume2, name = 'resume2'),
    
    path('resumetype4/',resumetype4, name='resumetype4'),
    path('resume3/', gen_resume3, name = 'resume3'),
    
    path("admin/", admin.site.urls),
]