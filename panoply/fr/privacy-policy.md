---
layout: panoply-doc
lang: fr
title: "Politique de confidentialité de Panoply"
description: "Panoply ne collecte rien, n’envoie rien et n’a pas de serveur. Ce à quoi l’app peut accéder sur votre iPhone, et pourquoi."
permalink: /panoply/fr/privacy-policy/
---

# Politique de confidentialité de Panoply

**En vigueur depuis le :** 1er juin 2026
**Dernière mise à jour :** 29 décembre 2026

Cette politique explique comment Panoply traite vos informations. Panoply (« l’app », « nous », « je ») est publié par Marcos Barbero, un développeur indépendant qui travaille seul. C’est une application iOS distribuée sur l’App Store d’Apple.

En bref, Panoply ne collecte rien, ne transmet rien et n’a pas de serveur. La version complète suit. C’est une traduction de la [politique en anglais]({{ site.baseurl }}/panoply/privacy-policy/).

## 1. Informations collectées

**Panoply ne collecte, ne conserve, ne transmet et ne partage aucune donnée permettant de vous identifier.**

Plus précisément, Panoply ne collecte pas :

- votre nom, votre adresse e-mail, votre numéro de téléphone, votre adresse postale ni votre identifiant Apple
- votre position, vos coordonnées GPS ni votre adresse IP
- vos contacts, les événements de votre calendrier ni vos messages
- l’identifiant de votre appareil (IDFA / IDFV), un identifiant publicitaire ni aucun identifiant commun à plusieurs apps
- les boutons que vous touchez, les fonctions que vous utilisez ni le temps passé dans l’app
- les rapports de plantage. Panoply n’intègre aucun logiciel tiers pour cela. Ceux d’Apple s’activent ou se désactivent sur votre appareil dans Réglages → Confidentialité et sécurité → Analyse et améliorations.

## 2. Accès à vos données

Panoply demande l’accès à la photothèque d’iOS :

- **Choisir des photos.** Quand vous touchez « Choisir une photo » ou un outil, iOS affiche son propre sélecteur de photos. C’est lui, et non Panoply, qui décide des photos affichées. Panoply ne reçoit que celles que vous choisissez. Avec l’accès limité, Panoply ne voit que les photos que vous avez autorisées.
- **Enregistrer les exports (lecture et écriture).** Quand vous touchez **Exporter le carrousel**, **Enregistrer dans l’album Panoply** ou **Exporter la vidéo**, Panoply enregistre le résultat dans un album dédié nommé **« Panoply »** dans Photos. Pour cela, il lui faut un accès en lecture et en écriture, car il doit retrouver cet album dans votre photothèque et le réutiliser au lieu d’en créer un nouveau à chaque fois. Panoply utilise cet accès **uniquement** pour trouver son album et y écrire. Il n’ouvre, n’analyse, n’indexe et ne transmet aucune autre photo de votre photothèque. Avec un accès limité, vos exports sont bien enregistrés, mais ils ne sont pas toujours placés dans l’album.

Vous pouvez retirer cet accès à tout moment dans Réglages → Panoply.

## 3. Stockage sur l’appareil

Panoply conserve ces données uniquement sur votre appareil :

- Le format d’export choisi (JPEG ou PNG), dans `UserDefaults`, pour que l’app s’en souvienne au prochain lancement. Il se trouve dans l’espace privé de l’app et disparaît avec elle.
- L’identifiant de votre album « Panoply », dans `UserDefaults`, pour que chaque export rejoigne le même album. C’est une référence qui n’a de sens que sur l’appareil, elle aussi dans l’espace privé de l’app.
- Les fichiers temporaires des volets pendant l’export, dans le dossier `tmp/` de l’app. iOS les supprime automatiquement et ils ne quittent jamais l’espace de l’app.

Panoply ne tient **aucune** base de données, aucun historique ni aucun fichier de réglages exportable. Rien de ce que Panoply écrit ne quitte votre appareil.

## 4. Abonnements

Panoply propose un abonnement **Premium** facultatif, mensuel ou annuel, sur l’App Store d’Apple. Les abonnements reposent entièrement sur StoreKit, le système d’Apple :

- Le paiement se fait entre vous et Apple. Panoply ne voit jamais votre moyen de paiement, votre adresse de facturation ni l’adresse e-mail de votre identifiant Apple.
- StoreKit détermine sur votre appareil si vous êtes abonné. Panoply lui demande « cette personne a-t-elle Premium ? » et StoreKit répond sur place. Panoply n’interroge jamais un autre serveur pour le vérifier.
- **Restaurer les achats**, dans les réglages, appelle `AppTransaction.refresh()` d’Apple. La demande va d’Apple à Apple.

La résiliation et les remboursements passent par votre identifiant Apple, pas par Panoply. « Comment annuler l’abonnement », dans les réglages, ouvre la page des abonnements d’Apple (`https://apps.apple.com/account/subscriptions`).

## 5. SDK tiers

**Panoply n’intègre aucun SDK tiers.** L’app utilise uniquement :

- Des frameworks d’Apple : `SwiftUI`, `PhotosUI`, `Photos`, `ImageIO`, `CoreGraphics`, `StoreKit`, `Foundation`, `Observation`.
- Le code source de Panoply.

Il n’y a aucun SDK d’analyse, de rapport de plantage, de publicité, d’attribution, de messagerie, d’assistance ou de test A/B.

## 6. Réseau

Panoply n’envoie aucune requête réseau en fonctionnement normal. Tout le découpage se fait sur l’appareil. La seule activité réseau liée à l’app est la suivante :

- Les requêtes à l’App Store et à StoreKit, lancées par le StoreKit d’Apple quand vous utilisez la page Premium ou touchez Restaurer les achats. Panoply ne les lance pas, ne les achemine pas et ne les modifie pas.
- L’activité automatique d’iOS en arrière-plan (annonces de mises à jour, vérification des reçus par Apple, etc.). Panoply ne la voit pas, et seul le système la gère.

## 7. Enfants

Panoply ne collecte sciemment aucune information sur qui que ce soit, enfants compris. L’app ne demande pas l’âge, car elle ne collecte ni ne traite rien qui l’exigerait.

## 8. Modifications de cette politique

Si Panoply reçoit un jour une fonction qui change une affirmation de ce document, par exemple des rapports de plantage facultatifs que vous devriez accepter expressément, cette politique sera mise à jour avant la sortie de la fonction, et la date de **Dernière mise à jour** en haut de la page changera.

Les changements importants seront aussi annoncés dans les notes de version sur l’App Store.

## 9. Contact

Envoyez vos questions sur cette politique à **panoply@marcosbarbero.com**.

L’adresse publique de la politique en anglais est <https://marcosbarbero.github.io/docs/panoply/privacy-policy/>.
