from django.urls import path
from . import views

urlpatterns = [
   path('', views.homepage),
   path('about/', views.about),
   path('cats/', views.cat_list),
   path('cats/<int:id>/', views.cat_detail),
   path('cats/create/', views.CatCreateView.as_view()),
   path('cats/<int:id>/edit/', views.update_cat),
   path('cats/<int:id>/delete/', views.delete_cat),

   path('breads/create/', views.BreadCreateView.as_view()),
   path('breads/', views.BreadListView.as_view()),
   path('breads/<int:id>/', views.BreadDetailView.as_view()),
   path('breads/<int:id>/edit/', views.BreadUpdateView.as_view()),
   path('breads/<int:id>/delete/', views.BreadDeleteView.as_view()),

   path('auth/sign-up/', views.SignUpView.as_view()),
]
