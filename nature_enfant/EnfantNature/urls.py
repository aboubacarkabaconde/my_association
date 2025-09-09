from django.urls import path
from . import views


urlpatterns = [
    path('', views.AccueilView.as_view(), name='accueil'),
    path('association/', views.association_view, name='association'),
    path('actualites/', views.ActualiteListView.as_view(), name='actualites'),
    path('actualites/<int:pk>/', views.ActualiteDetailView.as_view(), name='actualite_detail'),
    path('beneficiaires/', views.BeneficiaireListView.as_view(), name='beneficiaires'),
    path('inscription/', views.inscription_membre, name='inscription'),
    path('contact/', views.contact_view, name='contact'),
    path('evenements/<int:evenement_id>/inscription/', views.inscription_evenement, name='inscription_evenement'),
    path('inscription-success/<int:inscription_id>/', views.inscription_evenement_success, name='inscription_evenement_success'),
    
    # Nouvelles URLs pour les fonctionnalités avancées
    path('faire-un-don/', views.faire_don, name='faire_don'),
    path('parrainage/', views.parrainer_beneficiaire, name='parrainage'),
    path('parrainage/<int:beneficiaire_id>/', views.parrainer_beneficiaire, name='parrainage_beneficiaire'),
    path('projets/', views.ProjetListView.as_view(), name='projets'),
    path('projets/<int:pk>/', views.ProjetDetailView.as_view(), name='projet_detail'),
    path('evenements/', views.EvenementListView.as_view(), name='evenements'),
    path('evenements/<int:evenement_id>/inscription/', views.inscription_evenement, name='inscription_evenement'),
    path('mon-compte/', views.tableau_de_bord, name='tableau_de_bord'),
    path('membres/', views.liste_membres, name='membres'),
     # URLs pour les projets
    path('projets/', views.ProjetListView.as_view(), name='projets'),
    path('projets/<int:pk>/', views.ProjetDetailView.as_view(), name='projet_detail'),
    path('inscription/', views.inscription, name='inscription'),
    path('inscription/success/', views.inscription_success, name='inscription_success'),
    # ... autres URLs
    
    # URLs pour les événements
    path('evenements/', views.EvenementListView.as_view(), name='evenements'),
    path('evenements/<int:evenement_id>/inscription/', views.inscription_evenement, name='inscription_evenement'),
     path('inscription/', views.inscription, name='inscription'),
    path('inscription/success/', views.inscription_success, name='inscription_success'),
    # Ou avec ID si nécessaire
    path('inscription/success/<int:inscription_id>/', views.inscription_success, name='inscription_success'),

]