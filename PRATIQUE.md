# README

Voici une liste de tickets répartis par thématique. À chaque partie, tu vas choisir quelques tickets à analyser, discuter et implémenter.

L’objectif est de te voir réfléchir et trouver des solutions. Ce n'est pas grave si l'implémentation n'est pas parfaite.


## 🎯 Structure du test

- **Partie 1 – Analyse de bugs et comportements inattendus**
- **Partie 2 – Nouvelles fonctionnalités**
- **Partie 3 – Nouvelles routes et algorithmie**

## 🕵️ Partie 1 — Bugs et comportements inattendus

> Comportements remontés par des utilisateurs. Il faut diagnostiquer les problèmes et proposer une solution.

1. **Suppression d’utilisateur supprime aussi ses messages**  
   Pourquoi ? Comment éviter ça ?

2. **Messages pas toujours bien ordonnés dans une conversation**  
   Comment garantir l'ordre d'affichage ?

3. **Conversations marquées comme "Lues" alors qu'elles ne le sont pas**  
   Pourquoi ?

4. **Impossible de retrouver une conversation existante entre utilisateurs**  
   Voir ce qui se passe lorsque l'on appelle [/conversations/retrieve_similar/]().

## 🛠️ Partie 2 — Nouvelles fonctionnalités

> Dans cette partie, il s'agit d'implémenter de nouvelles fonctionnalités.

1. **Photo de profil pour les utilisateurs**  
   Comment faire pour que les utilisateurs aient des photos de profil.

2. **Communautés d'utilisateurs**  
    Une communauté est un groupe d'utilisateur qui a le droit de voir des conversations liées à cette communauté.

3. **Date d’ajout d’un utilisateur dans une conversation**  
    On aimerait pouvoir savoir à quelle date un utilisateur a été rajouté dans une conversation.

4. **Administrateurs dans une conversation**  
    On aimerait que certains utilisateurs d'une conversation puissent être administrateurs.

5. **Statut "Lue/Non lue" à refaire correctement**  
    Réimplémenter de façon correcte la fonctionnalité de statut "Lue/Non lue" d'une conversation.

6. **Notifications sur nouveaux messages**  
    On aimerait que les utilisateurs soient notifiés lorsqu'ils reçoivent un nouveau message. Si possible avec possibilité de mettre en sourdine une conversation ou désactivation complètement les notifications pour un utilisateur.

## 🔍 Partie 3 — Nouvelles routes et algorithmie

> On passe à des routes d’API plus poussées qui vont comporter un peu plus de logique.

> [!TIP]
> Tu peux implémenter une route via une `APIView` et l’ajouter dans `urls.py` comme suit :

```
class CustomView(APIView):
    def get(self, request):
        return Response()
```

```
urlpatterns.append(path('custom/', CustomView.as_view(), name="custom"))
```

---

1. **Nombre de messages envoyés par un utilisateur par jour**   
    On aimerait avoir des statistiques sur le nombre de messages envoyés par un utilisateur par jour.

2. **Recherche textuelle dans les messages**  
    On aimerait pouvoir faire de la recherche textuelle sur les messages. Implémenter une version très basique.

3. **Suggestion d’amis**  
    On veut pouvoir trouver les amis d'amis d'un utilisateur.

4. **Chemin entre deux utilisateurs**  
   Existe-t-il ? Quelle est la longueur minimale ?

5. **Score d’influence d’un utilisateur**  
   On calcule un score d'influence en fonction des personnes avec lesquelles il a une conversation : +5 (contacts directs), +2 (à 2 degrés), +1 (3-4 degrés).
