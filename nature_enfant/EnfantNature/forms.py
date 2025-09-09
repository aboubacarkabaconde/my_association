
# EnfantNature/forms.py
from django import forms
from .models import Membre,Don,Actualite, Beneficiaire, Don, Projet, Parrainage, Commentaire, Evenement, InscriptionEvenement, TypeDon





class MembreForm(forms.ModelForm):
    class Meta:
        model = Membre
        fields = ['nom', 'prenom', 'telephone', 'adresse', 'email']
        widgets = {
            'nom': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Votre nom'}),
            'prenom': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Votre prénom'}),
            'telephone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Votre téléphone'}),
            'adresse': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Votre adresse', 'rows': 3}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Votre email'}),
        }

class ContactForm(forms.Form):
    nom = forms.CharField(max_length=100, widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Votre nom'}))
    email = forms.EmailField(widget=forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Votre email'}))
    sujet = forms.CharField(max_length=200, widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Sujet'}))
    message = forms.CharField(widget=forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Votre message', 'rows': 5}))


class DonForm(forms.ModelForm):
    class Meta:
        model = Don
        fields = ['nom', 'email', 'montant', 'type_don', 'message', 'est_annonyme']
        widgets = {
            'nom': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Votre nom'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Votre email'}),
            'montant': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Montant (€)', 'min': '1', 'step': '0.01'}),
            'type_don': forms.Select(attrs={'class': 'form-control'}),
            'message': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Un message (optionnel)', 'rows': 3}),
        }    



# EnfantNature/forms.py

class MembreForm(forms.ModelForm):
    class Meta:
        model = Membre
        fields = ['nom', 'prenom', 'telephone', 'adresse', 'email', 'est_benevole', 'competences']
        widgets = {
            'nom': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Votre nom'}),
            'prenom': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Votre prénom'}),
            'telephone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Votre téléphone'}),
            'adresse': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Votre adresse', 'rows': 3}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Votre email'}),
            'competences': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Vos compétences', 'rows': 3}),
        }

class ContactForm(forms.Form):
    nom = forms.CharField(max_length=100, widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Votre nom'}))
    email = forms.EmailField(widget=forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Votre email'}))
    sujet = forms.CharField(max_length=200, widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Sujet'}))
    message = forms.CharField(widget=forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Votre message', 'rows': 5}))

class DonForm(forms.ModelForm):
    class Meta:
        model = Don
        fields = ['nom', 'email', 'montant', 'type_don', 'message', 'est_annonyme']
        widgets = {
            'nom': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Votre nom'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Votre email'}),
            'montant': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Montant (€)', 'min': '1', 'step': '0.01'}),
            'type_don': forms.Select(attrs={'class': 'form-control'}),
            'message': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Un message (optionnel)', 'rows': 3}),
        }

class ParrainageForm(forms.ModelForm):
    class Meta:
        model = Parrainage
        fields = ['beneficiaire', 'montant_mensuel', 'message']
        widgets = {
            'beneficiaire': forms.Select(attrs={'class': 'form-control'}),
            'montant_mensuel': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Montant mensuel (€)', 'min': '10', 'step': '0.01'}),
            'message': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Un message pour votre filleul', 'rows': 3}),
        }

class CommentaireForm(forms.ModelForm):
    class Meta:
        model = Commentaire
        fields = ['contenu']
        widgets = {
            'contenu': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Votre commentaire', 'rows': 3}),
        }

class InscriptionEvenementForm(forms.ModelForm):
    class Meta:
        model = InscriptionEvenement
        fields = ['nombre_personnes']
        widgets = {
            'nombre_personnes': forms.NumberInput(attrs={'class': 'form-control', 'min': '1', 'max': '10'}),
        }

# Formulaires supplémentaires utiles

class ActualiteForm(forms.ModelForm):
    class Meta:
        model = Actualite
        fields = ['titre', 'slug', 'contenu', 'resume', 'image', 'categorie', 'tags', 'est_publie']
        widgets = {
            'titre': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Titre de l\'actualité'}),
            'slug': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'slug-de-l-actualite'}),
            'resume': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Résumé court', 'rows': 3}),
            'contenu': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Contenu détaillé', 'rows': 10}),
            'categorie': forms.Select(attrs={'class': 'form-control'}),
            'tags': forms.SelectMultiple(attrs={'class': 'form-control'}),
        }

class ProjetForm(forms.ModelForm):
    class Meta:
        model = Projet
        fields = ['titre', 'slug', 'description', 'objectif_financier', 'date_debut', 'date_fin', 'image', 'statut', 'beneficiaires']
        widgets = {
            'titre': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Titre du projet'}),
            'slug': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'slug-du-projet'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Description du projet', 'rows': 5}),
            'objectif_financier': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Objectif financier (€)'}),
            'date_debut': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'date_fin': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'statut': forms.Select(attrs={'class': 'form-control'}),
            'beneficiaires': forms.SelectMultiple(attrs={'class': 'form-control'}),
        }

class EvenementForm(forms.ModelForm):
    class Meta:
        model = Evenement
        fields = ['titre', 'type_evenement', 'description', 'date_debut', 'date_fin', 'lieu', 'image', 'prix', 'places_disponibles']
        widgets = {
            'titre': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Titre de l\'événement'}),
            'type_evenement': forms.Select(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Description de l\'événement', 'rows': 5}),
            'date_debut': forms.DateTimeInput(attrs={'class': 'form-control', 'type': 'datetime-local'}),
            'date_fin': forms.DateTimeInput(attrs={'class': 'form-control', 'type': 'datetime-local'}),
            'lieu': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Lieu de l\'événement'}),
            'prix': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Prix (€)', 'step': '0.01'}),
            'places_disponibles': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Nombre de places'}),
        }

class BeneficiaireForm(forms.ModelForm):
    class Meta:
        model = Beneficiaire
        fields = ['nom', 'prenom', 'age', 'description', 'histoire', 'besoins', 'image', 'est_actif']
        widgets = {
            'nom': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nom'}),
            'prenom': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Prénom'}),
            'age': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Âge'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Description', 'rows': 3}),
            'histoire': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Histoire personnelle', 'rows': 5}),
            'besoins': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Besoins spécifiques', 'rows': 3}),
        }        






class InscriptionForm(forms.ModelForm):
    # Champs supplémentaires si nécessaire
    accepte_charte = forms.BooleanField(
        required=True,
        label="J'accepte la charte de l'association",
        error_messages={'required': 'Vous devez accepter la charte pour vous inscrire.'}
    )
    
    class Meta:
        model = Membre
        fields = ['prenom', 'nom', 'email', 'poste', 'description', 'role']
        labels = {
            'prenom': 'Prénom',
            'nom': 'Nom',
            'email': 'Adresse email',
            'poste': 'Poste/fonction',
            'description': 'Présentation',
            'role': 'Rôle souhaité',
        }
        help_texts = {
            'email': 'Votre adresse email sera utilisée pour vous contacter.',
            'description': 'Présentez-vous en quelques mots (optionnel).',
        }
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4}),
            'role': forms.Select(choices=Membre.ROLE_CHOICES),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Ajouter des classes Bootstrap aux champs
        for field_name, field in self.fields.items():
            if field_name != 'accepte_charte':
                field.widget.attrs.update({'class': 'form-control'})
            else:
                field.widget.attrs.update({'class': 'form-check-input'})        