from django.urls import path

from .views import home_page_view, AboutPageView

# urlpatterns variable which is used in django project to map the views
# DON't Change the variable name
urlpatterns = [
  path("", home_page_view, name="home"),
  path("about/", AboutPageView.as_view(), name="about"),
]