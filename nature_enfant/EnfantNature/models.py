from django.db import models
from django.core.validators import RegexValidator, MinValueValidator
from django.contrib.auth.models import User
from django.utils import timezone


# EnfantNature/models.py



class Membre(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, null=True, blank=True)
    ROLE_CHOICES = [
        ('bureau', 'Membre du Bureau'),
        ('benevole', 'Bénévole'),
        ('membre', 'Membre Actif'),
    ]
    telephone_regex = RegexValidator(
        regex=r'^\+?1?\d{9,15}$',
        message="Le numéro de téléphone doit être au format: '+999999999'. Jusqu'à 15 chiffres."
    )
    nom = models.CharField(max_length=100)
    prenom = models.CharField(max_length=100)
    telephone = models.CharField(validators=[telephone_regex], max_length=17)
    poste = models.CharField(max_length=200)
    photo = models.ImageField(upload_to='membres/', blank=True, null=True)
    description = models.TextField(blank=True)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='membre')
    adresse = models.TextField()
    email = models.EmailField()
    date_inscription = models.DateTimeField(auto_now_add=True)
    est_benevole = models.BooleanField(default=False)
    competences = models.TextField(blank=True, null=True)
    
    def __str__(self):
        return f"{self.prenom} {self.nom}"
    

class CategorieActualite(models.Model):
    nom = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    slug = models.SlugField(unique=True)
    
    def __str__(self):
        return self.nom

class Tag(models.Model):
    nom = models.CharField(max_length=50)
    slug = models.SlugField(unique=True)
    
    def __str__(self):
        return self.nom

class Actualite(models.Model):
    titre = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    contenu = models.TextField()
    resume = models.TextField(max_length=300, blank=True)
    date_publication = models.DateTimeField(auto_now_add=True)
    date_modification = models.DateTimeField(auto_now=True)
    image = models.ImageField(upload_to='actualites/', blank=True, null=True)
    categorie = models.ForeignKey(CategorieActualite, on_delete=models.CASCADE)
    auteur = models.ForeignKey(User, on_delete=models.CASCADE)
    tags = models.ManyToManyField(Tag, blank=True)
    est_publie = models.BooleanField(default=True)
    nombre_vues = models.PositiveIntegerField(default=0)
    
    def __str__(self):
        return self.titre
    
    def incrementer_vues(self):
        self.nombre_vues += 1
        self.save()




class Commentaire(models.Model):
    actualite = models.ForeignKey(Actualite, on_delete=models.CASCADE, related_name='commentaires')
    auteur = models.ForeignKey(User, on_delete=models.CASCADE)
    contenu = models.TextField()
    date_creation = models.DateTimeField(auto_now_add=True)
    est_approuve = models.BooleanField(default=False)
    
    class Meta:
        ordering = ['-date_creation']
    
    def __str__(self):
        return f"Commentaire de {self.auteur} sur {self.actualite.titre}"

class Beneficiaire(models.Model):
    nom = models.CharField(max_length=100)
    prenom = models.CharField(max_length=100)
    age = models.PositiveIntegerField()
    description = models.TextField()
    histoire = models.TextField(blank=True)
    besoins = models.TextField(blank=True)
    image = models.ImageField(upload_to='beneficiaires/', blank=True, null=True)
    date_ajout = models.DateTimeField(auto_now_add=True)
    est_actif = models.BooleanField(default=True)
    
    def __str__(self):
        return f"{self.prenom} {self.nom}"
    







class Partenaire(models.Model):
    nom = models.CharField(max_length=100)
    logo = models.ImageField(upload_to='partenaires/')
    site_web = models.URLField(blank=True)
    description = models.TextField(blank=True)
    
    def __str__(self):
        return self.nom

class Slide(models.Model):
    titre = models.CharField(max_length=200)
    description = models.TextField()
    image = models.ImageField(upload_to='slides/')
    ordre = models.PositiveIntegerField(default=0)
    actif = models.BooleanField(default=True)
    lien = models.URLField(blank=True)
    
    class Meta:
        ordering = ['ordre']
    
    def __str__(self):
        return self.titre





class TypeDon(models.Model):
    nom = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    
    def __str__(self):
        return self.nom
    
    
class Don(models.Model):
    STATUT_CHOICES = (
        ('en_attente', 'En attente'),
        ('confirme', 'Confirmé'),
        ('annule', 'Annulé'),
    )
    
    donateur = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    nom = models.CharField(max_length=100)
    email = models.EmailField()
    montant = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(1.00)])
    type_don = models.ForeignKey(TypeDon, on_delete=models.CASCADE)
    message = models.TextField(blank=True)
    date_don = models.DateTimeField(auto_now_add=True)
    statut = models.CharField(max_length=20, choices=STATUT_CHOICES, default='en_attente')
    est_annonyme = models.BooleanField(default=False)
    
    class Meta:
        ordering = ['-date_don']
    
    def __str__(self):
        return f"Don de {self.montant}€ par {self.nom}"
    



    


# CORRECTION dans models.py
class Projet(models.Model):
    STATUT_PROJET = (
        ('en_cours', 'En cours'),
        ('termine', 'Terminé'),
        ('a_venir', 'À venir'),
    )
    
    titre = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    description = models.TextField()
    objectif_financier = models.DecimalField(max_digits=10, decimal_places=2)
    montant_actuel = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    date_debut = models.DateField()
    date_fin = models.DateField(blank=True, null=True)
    image = models.ImageField(upload_to='projets/')
    statut = models.CharField(max_length=20, choices=STATUT_PROJET, default='a_venir')
    
    # CORRECTION : ManyToMany simple sans modèle intermédiaire personnalisé
    beneficiaires = models.ManyToManyField(
        Beneficiaire, 
        blank=True,
        related_name='projets'
    )
    
    def pourcentage_finance(self):
        if self.objectif_financier > 0:
            return (self.montant_actuel / self.objectif_financier) * 100
        return 0
    
    def jours_restants(self):
        if self.date_fin and self.statut == 'en_cours':
            return (self.date_fin - timezone.now().date()).days
        return None
    
    def __str__(self):
        return self.titre

class Parrainage(models.Model):
    STATUT_PARRAINAGE = (
        ('en_attente', 'En attente'),
        ('actif', 'Actif'),
        ('termine', 'Terminé'),
    )
    
    parrain = models.ForeignKey(User, on_delete=models.CASCADE)
    beneficiaire = models.ForeignKey(Beneficiaire, on_delete=models.CASCADE)
    date_debut = models.DateField()
    date_fin = models.DateField(blank=True, null=True)
    montant_mensuel = models.DecimalField(max_digits=6, decimal_places=2)
    message = models.TextField(blank=True)
    statut = models.CharField(max_length=20, choices=STATUT_PARRAINAGE, default='en_attente')
    
    def __str__(self):
        return f"Parrainage de {self.beneficiaire} par {self.parrain}"

class Evenement(models.Model):
    TYPE_EVENEMENT = (
        ('collecte', 'Collecte de fonds'),
        ('sensibilisation', 'Sensibilisation'),
        ('formation', 'Formation'),
        ('autre', 'Autre'),
    )
    
    titre = models.CharField(max_length=200)
    type_evenement = models.CharField(max_length=20, choices=TYPE_EVENEMENT)
    description = models.TextField()
    date_debut = models.DateTimeField()
    date_fin = models.DateTimeField()
    lieu = models.CharField(max_length=200)
    image = models.ImageField(upload_to='evenements/', blank=True, null=True)
    prix = models.DecimalField(max_digits=6, decimal_places=2, default=0)
    places_disponibles = models.PositiveIntegerField(default=0)
    
    def __str__(self):
        return self.titre   


    

class InscriptionEvenement(models.Model):
    evenement = models.ForeignKey(
        'Evenement',  # Utilisation d'une référence string pour éviter les problèmes d'import
        on_delete=models.CASCADE,
        related_name='inscriptions'
    )
    participant = models.ForeignKey(User, on_delete=models.CASCADE)
    date_inscription = models.DateTimeField(auto_now_add=True)
    nombre_personnes = models.PositiveIntegerField(default=1)
    
    def __str__(self):
        return f"Inscription de {self.participant} à {self.evenement.titre}"
    
    class Meta:
        unique_together = ['evenement', 'participant']      
    


 
    






  