from django.contrib import admin

# Register your models here.
# EnfantNature/admin.py
from django.contrib import admin
from django.utils.html import format_html
from .models import (
    Membre, CategorieActualite, Tag, Actualite, Commentaire, 
    Beneficiaire, Partenaire, Slide, TypeDon, Don, 
    Projet, Parrainage, Evenement, InscriptionEvenement
)

# Personnalisation avancée du panneau d'administration
from django.contrib.admin import AdminSite

class CustomAdminSite(AdminSite):
    site_header = 'Administration Solidarité Enfants'
    site_title = 'Plateforme d\'administration'
    index_title = 'Gestion de l\'association'
    site_url = '/'
    
    def get_app_list(self, request):
        """
        Personnaliser l'ordre des applications dans l'admin
        """
        app_list = super().get_app_list(request)
        
        # Réorganiser l'ordre des applications
        ordered_apps = []
        app_order = [
            'EnfantNature',  # Notre application en premier
            'auth',          # Authentification et autorisation
        ]
        
        for app_name in app_order:
            for app in app_list:
                if app['app_label'] == app_name:
                    ordered_apps.append(app)
                    break
        
        # Ajouter les autres applications
        for app in app_list:
            if app['app_label'] not in app_order:
                ordered_apps.append(app)
                
        return ordered_apps

# Remplacement de l'admin site par défaut (décommentez si nécessaire)
# admin_site = CustomAdminSite(name='custom_admin')
# admin.site = admin_site

# Configuration de l'interface d'administration
admin.site.site_header = "Administration de l'Association Solidarité Enfants"
admin.site.site_title = "Plateforme d'administration"
admin.site.index_title = "Gestion de l'association"

# Classe d'administration pour les Membres
@admin.register(Membre)
class MembreAdmin(admin.ModelAdmin):
    list_display = ('nom', 'prenom', 'email', 'telephone', 'date_inscription', 'est_benevole')
    list_filter = ('est_benevole', 'date_inscription')
    search_fields = ('nom', 'prenom', 'email', 'telephone')
    list_per_page = 20
    ordering = ('-date_inscription',)

# Classe d'administration pour les Catégories d'Actualités
@admin.register(CategorieActualite)
class CategorieActualiteAdmin(admin.ModelAdmin):
    list_display = ('nom', 'slug')
    prepopulated_fields = {'slug': ('nom',)}
    search_fields = ('nom',)

# Classe d'administration pour les Tags
@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ('nom', 'slug')
    prepopulated_fields = {'slug': ('nom',)}
    search_fields = ('nom',)

# Classe d'administration pour les Actualités
@admin.register(Actualite)
class ActualiteAdmin(admin.ModelAdmin):
    list_display = ('titre', 'categorie', 'auteur', 'date_publication', 'est_publie', 'nombre_vues')
    list_filter = ('categorie', 'est_publie', 'date_publication', 'tags')
    search_fields = ('titre', 'contenu', 'resume')
    prepopulated_fields = {'slug': ('titre',)}
    filter_horizontal = ('tags',)
    list_editable = ('est_publie',)
    readonly_fields = ('nombre_vues', 'date_publication', 'date_modification')
    list_per_page = 20
    ordering = ('-date_publication',)
    
    fieldsets = (
        ('Informations générales', {
            'fields': ('titre', 'slug', 'categorie', 'tags', 'auteur')
        }),
        ('Contenu', {
            'fields': ('resume', 'contenu', 'image')
        }),
        ('Publication', {
            'fields': ('est_publie', 'date_publication', 'date_modification')
        }),
        ('Statistiques', {
            'fields': ('nombre_vues',),
            'classes': ('collapse',)
        }),
    )

# Classe d'administration pour les Commentaires
@admin.register(Commentaire)
class CommentaireAdmin(admin.ModelAdmin):
    list_display = ('auteur', 'actualite', 'date_creation', 'est_approuve')
    list_filter = ('est_approuve', 'date_creation')
    search_fields = ('auteur__username', 'actualite__titre', 'contenu')
    list_editable = ('est_approuve',)
    list_per_page = 20
    ordering = ('-date_creation',)

# Classe d'administration pour les Bénéficiaires
@admin.register(Beneficiaire)
class BeneficiaireAdmin(admin.ModelAdmin):
    list_display = ('nom', 'prenom', 'age', 'date_ajout', 'est_actif', 'afficher_image')
    list_filter = ('est_actif', 'age', 'date_ajout')
    search_fields = ('nom', 'prenom')
    list_editable = ('est_actif',)
    list_per_page = 20
    ordering = ('-date_ajout',)
    
    fieldsets = (
        ('Informations personnelles', {
            'fields': ('nom', 'prenom', 'age', 'image')
        }),
        ('Détails', {
            'fields': ('description', 'histoire', 'besoins')
        }),
        ('Statut', {
            'fields': ('est_actif',)
        }),
    )
    
    def afficher_image(self, obj):
        if obj.image:
            return format_html('<img src="{}" width="50" height="50" style="object-fit: cover; border-radius: 50%;" />', obj.image.url)
        return "Aucune image"
    afficher_image.short_description = 'Photo'

# Classe d'administration pour les Partenaires
@admin.register(Partenaire)
class PartenaireAdmin(admin.ModelAdmin):
    list_display = ('nom', 'afficher_logo', 'site_web')
    search_fields = ('nom', 'site_web')
    list_per_page = 20
    
    def afficher_logo(self, obj):
        if obj.logo:
            return format_html('<img src="{}" width="50" height="50" style="object-fit: contain;" />', obj.logo.url)
        return "Aucun logo"
    afficher_logo.short_description = 'Logo'

# Classe d'administration pour les Slides
@admin.register(Slide)
class SlideAdmin(admin.ModelAdmin):
    list_display = ('titre', 'ordre', 'actif', 'afficher_image')
    list_filter = ('actif',)
    list_editable = ('ordre', 'actif')
    ordering = ('ordre',)
    
    def afficher_image(self, obj):
        if obj.image:
            return format_html('<img src="{}" width="100" height="50" style="object-fit: cover;" />', obj.image.url)
        return "Aucune image"
    afficher_image.short_description = 'Aperçu'

# Classe d'administration pour les Types de Don
@admin.register(TypeDon)
class TypeDonAdmin(admin.ModelAdmin):
    list_display = ('nom',)
    search_fields = ('nom', 'description')

# Classe d'administration pour les Dons
@admin.register(Don)
class DonAdmin(admin.ModelAdmin):
    list_display = ('nom', 'montant', 'type_don', 'date_don', 'statut', 'est_annonyme')
    list_filter = ('statut', 'type_don', 'date_don', 'est_annonyme')
    search_fields = ('nom', 'email', 'message')
    readonly_fields = ('date_don',)
    list_editable = ('statut',)
    list_per_page = 30
    ordering = ('-date_don',)
    
    fieldsets = (
        ('Informations donateur', {
            'fields': ('donateur', 'nom', 'email', 'est_annonyme')
        }),
        ('Détails du don', {
            'fields': ('montant', 'type_don', 'message')
        }),
        ('Statut', {
            'fields': ('statut', 'date_don')
        }),
    )

# Classe d'administration pour les Projets
@admin.register(Projet)
class ProjetAdmin(admin.ModelAdmin):
    list_display = ('titre', 'objectif_financier', 'montant_actuel', 'pourcentage_completion', 'statut', 'date_debut')
    list_filter = ('statut', 'date_debut')
    search_fields = ('titre', 'description')
    prepopulated_fields = {'slug': ('titre',)}
    filter_horizontal = ('beneficiaires',)
    list_per_page = 20
    ordering = ('-date_debut',)
    
    def pourcentage_completion(self, obj):
        return f"{obj.pourcentage_finance():.1f}%"
    pourcentage_completion.short_description = 'Complétion'

# Classe d'administration pour les Parrainages
@admin.register(Parrainage)
class ParrainageAdmin(admin.ModelAdmin):
    list_display = ('parrain', 'beneficiaire', 'montant_mensuel', 'date_debut', 'statut')
    list_filter = ('statut', 'date_debut')
    search_fields = ('parrain__username', 'beneficiaire__nom', 'beneficiaire__prenom')
    list_editable = ('statut',)
    list_per_page = 20
    ordering = ('-date_debut',)

# Classe d'administration pour les Événements
@admin.register(Evenement)
class EvenementAdmin(admin.ModelAdmin):
    list_display = ('titre', 'type_evenement', 'date_debut', 'date_fin', 'lieu', 'prix')
    list_filter = ('type_evenement', 'date_debut')
    search_fields = ('titre', 'lieu', 'description')
    list_per_page = 20
    ordering = ('-date_debut',)

# Classe d'administration pour les Inscriptions aux Événements
@admin.register(InscriptionEvenement)
class InscriptionEvenementAdmin(admin.ModelAdmin):
    list_display = ('participant', 'evenement', 'date_inscription', 'nombre_personnes')
    list_filter = ('date_inscription', 'evenement')
    search_fields = ('participant__username', 'evenement__titre')
    readonly_fields = ('date_inscription',)
    list_per_page = 30
    ordering = ('-date_inscription',)

# Actions personnalisées pour l'admin
def marquer_comme_confirme(modeladmin, request, queryset):
    queryset.update(statut='confirme')
marquer_comme_confirme.short_description = "Marquer les dons sélectionnés comme confirmés"

def marquer_comme_actif(modeladmin, request, queryset):
    queryset.update(statut='actif')
marquer_comme_actif.short_description = "Marquer les parrainages sélectionnés comme actifs"

def publier_actualites(modeladmin, request, queryset):
    queryset.update(est_publie=True)
publier_actualites.short_description = "Publier les actualités sélectionnées"

# Ajout des actions aux modèles concernés
DonAdmin.actions = [marquer_comme_confirme]
ParrainageAdmin.actions = [marquer_comme_actif]
ActualiteAdmin.actions = [publier_actualites]