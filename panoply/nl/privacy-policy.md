---
layout: panoply-doc
lang: nl
title: "Privacybeleid van Panoply"
description: "Panoply verzamelt niets, verstuurt niets en heeft geen servers. Waar de app op je iPhone bij kan, en waarom."
permalink: /panoply/nl/privacy-policy/
---

# Privacybeleid van Panoply

**Geldig vanaf:** 1 juni 2026
**Laatst bijgewerkt:** 29 december 2026

Dit beleid legt uit hoe Panoply met je gegevens omgaat. Panoply (‘de app’, ‘wij’, ‘ik’) wordt uitgegeven door Marcos Barbero, een onafhankelijke ontwikkelaar die alleen werkt. Het is een iOS-app die je via de App Store van Apple krijgt.

Kort gezegd: Panoply verzamelt niets, verstuurt niets en heeft geen servers. Hieronder staat de volledige versie. Die is een vertaling van het [Engelse beleid]({{ site.baseurl }}/panoply/privacy-policy/).

## 1. Verzamelde gegevens

**Panoply verzamelt, bewaart, verstuurt en deelt geen gegevens waarmee je te identificeren bent.**

Panoply verzamelt in het bijzonder niet:

- je naam, e-mailadres, telefoonnummer, postadres of Apple ID
- je locatie, gps-coördinaten of IP-adres
- je contacten, agenda of berichten
- de identificatie van je apparaat (IDFA / IDFV), een reclame-ID of een andere identificatie die in meer apps werkt
- op welke knoppen je tikt, welke functies je gebruikt of hoelang je de app gebruikt
- crashrapporten. Panoply bevat daar geen software van derden voor. Apples eigen crashrapporten zet je op je apparaat aan of uit bij Instellingen → Privacy en beveiliging → Analyse en verbeteringen.

## 2. Toegang tot je gegevens

Panoply vraagt toegang tot de fotobibliotheek van iOS:

- **Foto’s kiezen.** Als je op ‘Een foto kiezen’ of op een tool tikt, toont iOS zijn eigen fotokiezer. Die kiezer bepaalt welke foto’s je ziet, niet Panoply. Panoply krijgt alleen de foto’s die je zelf kiest. Met beperkte toegang ziet Panoply alleen de foto’s die je hebt vrijgegeven.
- **Exports bewaren (lezen en schrijven).** Als je op **Carrousel exporteren**, **Opslaan in Panoply-album** of **Video exporteren** tikt, zet Panoply het resultaat in een eigen album **‘Panoply’** in Foto’s. Daarvoor zijn lees- en schrijfrechten nodig, omdat Panoply dat album in je bibliotheek moet terugvinden en hergebruiken, in plaats van elke keer een nieuw album te maken. Panoply gebruikt deze toegang **alleen** om het eigen album te vinden en erin te schrijven. Andere foto’s in je bibliotheek worden niet geopend, gescand, geïndexeerd of verstuurd. Geef je beperkte toegang, dan worden je exports gewoon bewaard, maar misschien niet in het album.

Je kunt deze toegang altijd intrekken bij Instellingen → Panoply.

## 3. Opslag op je apparaat

Panoply bewaart deze gegevens alleen op je apparaat:

- Het gekozen exportformaat (JPEG of PNG) in `UserDefaults`, zodat de app dat de volgende keer nog weet. Dit staat in de privéruimte van de app en verdwijnt als je de app verwijdert.
- De identificatie van je Panoply-album in `UserDefaults`, zodat elke export in hetzelfde album komt. Dit is een verwijzing die alleen op je apparaat iets betekent, ook in de privéruimte van de app.
- Tijdelijke bestanden van de tegels tijdens het exporteren, in de map `tmp/` van de app. iOS verwijdert ze automatisch en ze verlaten de ruimte van de app nooit.

Panoply houdt **geen** database, geschiedenis of exporteerbaar instellingenbestand bij. Niets wat Panoply wegschrijft verlaat je apparaat.

## 4. Abonnementen

Panoply biedt via de App Store van Apple een optioneel **Premium**-abonnement, per maand of per jaar. Abonnementen lopen volledig via StoreKit van Apple:

- De betaling is tussen jou en Apple. Panoply ziet je betaalmethode, factuuradres en het e-mailadres van je Apple ID nooit.
- StoreKit bepaalt op je apparaat of je een abonnement hebt. Panoply vraagt ‘heeft deze persoon Premium?’ en StoreKit antwoordt ter plekke. Panoply vraagt het nooit aan een andere server.
- **Aankopen herstellen** in de instellingen roept `AppTransaction.refresh()` van Apple aan. Het verzoek gaat van Apple naar Apple.

Opzeggen en terugbetalen gaat via je Apple ID, niet via Panoply. ‘Abonnement opzeggen’ in de instellingen opent Apples pagina voor abonnementen (`https://apps.apple.com/account/subscriptions`).

## 5. SDK’s van derden

**Panoply bevat geen enkele SDK van derden.** De app gebruikt alleen:

- Frameworks van Apple: `SwiftUI`, `PhotosUI`, `Photos`, `ImageIO`, `CoreGraphics`, `StoreKit`, `Foundation`, `Observation`.
- De broncode van Panoply zelf.

Er is geen SDK voor analyse, crashrapporten, reclame, attributie, chat, ondersteuning of A/B-tests.

## 6. Netwerk

Panoply doet bij normaal gebruik geen netwerkverzoeken. Het splitsen gebeurt helemaal op je apparaat. Het enige netwerkverkeer rond de app is:

- Verzoeken aan de App Store en StoreKit, gestart door Apples StoreKit als je de Premium-pagina gebruikt of op Aankopen herstellen tikt. Panoply start deze verzoeken niet, stuurt ze niet door en verandert ze niet.
- Automatische achtergrondactiviteit van iOS, zoals meldingen over updates en Apples controle van aankoopbewijzen. Panoply ziet daar niets van, dit regelt alleen het besturingssysteem.

## 7. Kinderen

Panoply verzamelt van niemand bewust gegevens, ook niet van kinderen. De app vraagt niet naar je leeftijd, omdat er niets wordt verzameld of verwerkt waarvoor dat nodig is.

## 8. Wijzigingen in dit beleid

Krijgt Panoply ooit een functie die iets in dit document verandert, bijvoorbeeld optionele crashrapporten waar je uitdrukkelijk mee moet instemmen, dan wordt dit beleid bijgewerkt voordat die functie uitkomt. De datum bij **Laatst bijgewerkt** bovenaan deze pagina verandert dan ook.

Grote wijzigingen staan ook in de versie-informatie in de App Store.

## 9. Contact

Vragen over dit beleid stuur je naar **panoply@marcosbarbero.com**.

Het openbare adres van het Engelse beleid is <https://marcosbarbero.github.io/docs/panoply/privacy-policy/>.
