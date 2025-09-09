from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse, JsonResponse
from django.views.generic import ListView, DetailView, TemplateView, CreateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.decorators import login_required
from django.db.models import Sum, Q
from django.core.paginator import Paginator
from django.utils import timezone
from .models import Membre, Actualite, Beneficiaire, Partenaire, Slide, Don, Projet,Parrainage, Commentaire, Evenement, InscriptionEvenement, CategorieActualite, Tag, TypeDon
from .forms import CommentaireForm, MembreForm, ContactForm, DonForm, ParrainageForm
from django.core.mail import send_mail, BadHeaderError
from django.http import HttpResponse
from django.conf import settings
from django.core.mail import EmailMultiAlternatives
from django.template.loader import render_to_string
from django.utils.html import strip_tags
from .models import Evenement, InscriptionEvenement
from .forms import InscriptionEvenementForm
from .forms import InscriptionForm








from .models import Membre, Actualite, Beneficiaire, Partenaire, Slide, Don, Projet, Parrainage, Commentaire, Evenement, InscriptionEvenement, CategorieActualite, Tag, TypeDon
from .forms import MembreForm, ContactForm, DonForm, ParrainageForm, CommentaireForm, InscriptionEvenementForm




class AccueilView(TemplateView):
    template_name = 'association/index.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['slides'] = Slide.objects.filter(actif=True).order_by('ordre')
        context['dernieres_actualites'] = Actualite.objects.filter(est_publie=True).order_by('-date_publication')[:3]
        context['projets_en_cours'] = Projet.objects.filter(statut='en_cours').order_by('-date_debut')[:2]
        context['total_dons'] = Don.objects.filter(statut='confirme').aggregate(Sum('montant'))['montant__sum'] or 0
        context['total_beneficiaires'] = Beneficiaire.objects.filter(est_actif=True).count()
        return context

def inscription_membre(request):
    if request.method == 'POST':
        form = MembreForm(request.POST)
        if form.is_valid():
            form.save()
            return render(request, 'association/inscription_success.html')
    else:
        form = MembreForm()
    
    return render(request, 'association/inscription.html', {'form': form})

class ActualiteListView(ListView):
    model = Actualite
    template_name = 'association/actualite.html'
    context_object_name = 'actualites'
    paginate_by = 6
    ordering = ['-date_publication']
    
    def get_queryset(self):
        queryset = super().get_queryset().filter(est_publie=True)
        categorie_id = self.request.GET.get('categorie')
        tag_slug = self.request.GET.get('tag')
        search_query = self.request.GET.get('q')
        
        if categorie_id and categorie_id != 'all':
            queryset = queryset.filter(categorie_id=categorie_id)
        
        if tag_slug:
            queryset = queryset.filter(tags__slug=tag_slug)
        
        if search_query:
            queryset = queryset.filter(
                Q(titre__icontains=search_query) | 
                Q(contenu__icontains=search_query) |
                Q(resume__icontains=search_query)
            )
        
        return queryset
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['categories'] = CategorieActualite.objects.all()
        context['tags'] = Tag.objects.all()
        context['search_query'] = self.request.GET.get('q', '')
        return context

class ActualiteDetailView(DetailView):
    model = Actualite
    template_name = 'association/actualite_detail.html'
    context_object_name = 'actualite'
    
    def get_queryset(self):
        return super().get_queryset().filter(est_publie=True)
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['actualites_recentes'] = Actualite.objects.filter(
            est_publie=True).exclude(id=self.object.id).order_by('-date_publication')[:3]
        context['commentaires'] = Commentaire.objects.filter(
            actualite=self.object, est_approuve=True).order_by('-date_creation')
        context['form_commentaire'] = CommentaireForm()
        
        # Incrémenter le compteur de vues
        if self.request.user.is_authenticated:
            self.object.incrementer_vues()
        
        return context
    
    def post(self, request, *args, **kwargs):
        self.object = self.get_object()
        form = CommentaireForm(request.POST)
        
        if form.is_valid():
            commentaire = form.save(commit=False)
            commentaire.actualite = self.object
            commentaire.auteur = request.user
            commentaire.save()
            return redirect('actualite_detail', pk=self.object.pk)
        
        context = self.get_context_data()
        context['form_commentaire'] = form
        return self.render_to_response(context)

class BeneficiaireListView(ListView):
    model = Beneficiaire
    template_name = 'association/beneficiaires.html'
    context_object_name = 'beneficiaires'
    paginate_by = 9
    
    def get_queryset(self):
        return super().get_queryset().filter(est_actif=True)
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['total_beneficiaires'] = Beneficiaire.objects.filter(est_actif=True).count()
        return context

def association_view(request):
    partenaires = Partenaire.objects.all()
    return render(request, 'association/association.html', {'partenaires': partenaires})

def contact_view(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            # Envoyer l'email ou traiter le formulaire
            return render(request, 'association/contact_success.html')
    else:
        form = ContactForm()
    
    return render(request, 'association/contact.html', {'form': form})

# Nouvelles vues pour les fonctionnalités avancées

def faire_don(request):
    if request.method == 'POST':
        form = DonForm(request.POST)
        if form.is_valid():
            if request.user.is_authenticated:
                don = form.save(commit=False)
                don.donateur = request.user
                don.save()
            else:
                form.save()
            
            # Rediriger vers une page de confirmation ou traitement de paiement
            return render(request, 'association/don_success.html')
    else:
        form = DonForm()
    
    types_don = TypeDon.objects.all()
    return render(request, 'association/faire_don.html', {'form': form, 'types_don': types_don})

@login_required
def parrainer_beneficiaire(request, beneficiaire_id=None):
    beneficiaire = None
    if beneficiaire_id:
        beneficiaire = get_object_or_404(Beneficiaire, id=beneficiaire_id, est_actif=True)
    
    if request.method == 'POST':
        form = ParrainageForm(request.POST)
        if form.is_valid():
            parrainage = form.save(commit=False)
            parrainage.parrain = request.user
            parrainage.date_debut = timezone.now().date()
            parrainage.save()
            
            return render(request, 'association/parrainage_success.html')
    else:
        initial = {}
        if beneficiaire:
            initial['beneficiaire'] = beneficiaire
        
        form = ParrainageForm(initial=initial)
    
    beneficiaires = Beneficiaire.objects.filter(est_actif=True)
    return render(request, 'association/parrainage.html', {
        'form': form, 
        'beneficiaires': beneficiaires,
        'beneficiaire_selected': beneficiaire
    })

class ProjetListView(ListView):
    model = Projet
    template_name = 'association/projets.html'
    context_object_name = 'projets'
    
    def get_queryset(self):
        return Projet.objects.all().order_by('-date_debut')

class ProjetDetailView(DetailView):
    model = Projet
    template_name = 'association/projet_detail.html'
    context_object_name = 'projet'

class EvenementListView(ListView):
    model = Evenement
    template_name = 'association/evenements.html'
    context_object_name = 'evenements'
    
    def get_queryset(self):
        now = timezone.now()
        return Evenement.objects.filter(date_fin__gte=now).order_by('date_debut')

@login_required
def inscription_evenement(request, evenement_id):
    evenement = get_object_or_404(Evenement, id=evenement_id)
    
    if request.method == 'POST':
        form = InscriptionEvenementForm(request.POST) # type: ignore
        if form.is_valid():
            inscription = form.save(commit=False)
            inscription.evenement = evenement
            inscription.participant = request.user
            inscription.save()
            
            return render(request, 'association/inscription_evenement_success.html', {'evenement': evenement})
    else:
        form = InscriptionEvenementForm() # type: ignore
    
    return render(request, 'association/inscription_evenement.html', {
        'form': form, 
        'evenement': evenement
    })



def liste_membres(request):
    membres = Membre.objects.all()  # Si vous avez un modèle Membre
    return render(request, 'association/membres.html', {'membres': membres})



def inscription_evenement_success(request, inscription_id):
    # Récupérer l'inscription spécifique ou retourner une 404 si non trouvée
    inscription = get_object_or_404(InscriptionEvenement, id=inscription_id)
    
    # Rendre un template de succès avec les détails de l'inscription
    return render(request, 'inscription_success.html', {'inscription': inscription})





@login_required
def tableau_de_bord(request):
    dons = Don.objects.filter(donateur=request.user).order_by('-date_don')
    parrainages = Parrainage.objects.filter(parrain=request.user).order_by('-date_debut')
    inscriptions = InscriptionEvenement.objects.filter(participant=request.user).order_by('-date_inscription')
    
    total_dons = dons.aggregate(Sum('montant'))['montant__sum'] or 0
    total_parrainages = parrainages.aggregate(Sum('montant_mensuel'))['montant_mensuel__sum'] or 0
    
    return render(request, 'association/tableau_de_bord.html', {
        'dons': dons,
        'parrainages': parrainages,
        'inscriptions': inscriptions,
        'total_dons': total_dons,
        'total_parrainages': total_parrainages,
    })


# views.py


# views.py

@login_required
def inscription_evenement(request, evenement_id):
    evenement = get_object_or_404(Evenement, id=evenement_id)
    
    if request.method == 'POST':
        form = InscriptionEvenementForm(request.POST)
        if form.is_valid():
            inscription = form.save(commit=False)
            inscription.evenement = evenement
            inscription.participant = request.user
            inscription.save()
            
            # Rediriger vers une page de confirmation
            return redirect('inscription_evenement_success', inscription_id=inscription.id)
    else:
        form = InscriptionEvenementForm()
    
    return render(request, 'association/inscription_evenement.html', {
        'form': form, 
        'evenement': evenement
    })


def envoyer_email_contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            sujet = form.cleaned_data['sujet']
            message = form.cleaned_data['message']
            email_expediteur = form.cleaned_data['email']
            
            try:
                # Envoi de l'email à l'administrateur
                send_mail(
                    sujet,
                    f"Message de {email_expediteur}:\n\n{message}",
                    email_expediteur,
                    [settings.EMAIL_HOST_USER],  # Email de destination
                    fail_silently=False,
                )
                
                # Email de confirmation à l'utilisateur
                send_mail(
                    'Confirmation de réception de votre message',
                    'Nous avons bien reçu votre message et vous répondrons dans les plus brefs délais.',
                    settings.DEFAULT_FROM_EMAIL,
                    [email_expediteur],
                    fail_silently=False,
                )
                
                return render(request, 'contact_success.html')
                
            except BadHeaderError:
                return HttpResponse('En-tête invalide.')
            
    else:
        form = ContactForm()
    
    return render(request, 'contact.html', {'form': form})



def envoyer_email_html(destinataire, sujet, template, context):
    html_content = render_to_string(template, context)
    text_content = strip_tags(html_content)  # Version texte
    
    email = EmailMultiAlternatives(
        sujet,
        text_content,
        settings.DEFAULT_FROM_EMAIL,
        [destinataire]
    )
    email.attach_alternative(html_content, "text/html")
    email.send()


class ProjetListView(ListView):
    model = Projet
    template_name = 'association/projets.html'
    context_object_name = 'projets'
    
    def get_queryset(self):
        return Projet.objects.all().order_by('-date_debut')
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # Ajoutez des données supplémentaires si nécessaire
        return context

class ProjetDetailView(DetailView):
    model = Projet
    template_name = 'association/projet_detail.html'
    context_object_name = 'projet'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # Ajoutez des données supplémentaires si nécessaire
        return context

class EvenementListView(ListView):
    model = Evenement
    template_name = 'association/evenements.html'
    context_object_name = 'evenements'
    
    def get_queryset(self):
        now = timezone.now()
        return Evenement.objects.filter(date_fin__gte=now).order_by('date_debut')
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # Ajoutez des données supplémentaires si nécessaire
        return context

@login_required
def inscription_evenement(request, evenement_id):
    evenement = get_object_or_404(Evenement, id=evenement_id)
    
    if request.method == 'POST':
        form = InscriptionEvenementForm(request.POST)
        if form.is_valid():
            inscription = form.save(commit=False)
            inscription.evenement = evenement
            inscription.participant = request.user
            inscription.save()
            
            return render(request, 'association/inscription_evenement_success.html', {'evenement': evenement})
    else:
        form = InscriptionEvenementForm()
    
    return render(request, 'association/inscription_evenement.html', {
        'form': form, 
        'evenement': evenement
    })    



from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Membre
from .forms import InscriptionForm  # Import correct

def inscription(request):
    if request.method == 'POST':
        form = InscriptionForm(request.POST)
        if form.is_valid():
            # Créer le membre mais ne pas encore sauvegarder
            membre = form.save(commit=False)
            # Définir d'autres champs si nécessaire
            membre.actif = True  # Le membre est actif
            membre.save()  # Maintenant sauvegarder
            
            # Message de succès
            messages.success(request, f'Merci {membre.prenom} ! Votre inscription a été envoyée avec succès.')
            
            # Redirection vers la page de succès
            return redirect('inscription_success')
    else:
        form = InscriptionForm()
    
    context = {
        'form': form,
        'title': 'Inscription à l\'association'
    }
    return render(request, 'association/inscription.html', context)

def inscription_success(request):
    return render(request, 'association/inscription_success.html')



