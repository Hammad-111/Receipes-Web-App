from django.contrib import admin
from django.urls import path
from home.views import *
from rec.views import *
from django.conf.urls.static import static
from django.conf import settings
from django.contrib.staticfiles.urls import staticfiles_urlpatterns
urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home , name="name"), 
    path('receipes', receipes , name="receipes"), 
    path('delete-receipe/<id>/' ,delete_receipe , name = "delete-receipe"),
    path('update-receipe/<id>/' ,update_receipe , name = "update-receipe"),
]



if settings.DEBUG:
        urlpatterns += static(settings.MEDIA_URL,
                              document_root=settings.MEDIA_ROOT)


urlpatterns += staticfiles_urlpatterns()