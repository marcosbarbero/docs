---
layout: panoply-doc
lang: de
title: "Panoply Datenschutzerklärung"
description: "Panoply sammelt nichts, sendet nichts und hat keine Server. Worauf die App auf deinem iPhone zugreifen kann und warum."
permalink: /panoply/de/privacy-policy/
---

# Datenschutzerklärung von Panoply

**Gültig ab:** 01.06.2026
**Zuletzt geändert:** 29.12.2026

Diese Erklärung beschreibt, wie Panoply mit deinen Daten umgeht. Panoply („die App“, „wir“, „ich“) wird von Marcos Barbero veröffentlicht, einem unabhängigen Entwickler, der allein arbeitet. Panoply ist eine iOS-App und wird über den App Store von Apple angeboten.

Kurz gesagt: Panoply sammelt nichts, überträgt nichts und hat keine Server. Hier folgt die ausführliche Fassung. Sie ist eine Übersetzung der [englischen Erklärung]({{ site.baseurl }}/panoply/privacy-policy/).

## 1. Erhobene Daten

**Panoply erhebt, speichert, überträgt und teilt keine personenbezogenen Daten.**

Im Einzelnen erhebt Panoply nicht:

- deinen Namen, deine E-Mail-Adresse, Telefonnummer, Postanschrift oder Apple-ID
- deinen Standort, deine GPS-Koordinaten oder deine IP-Adresse
- deine Kontakte, Kalendereinträge oder Nachrichten
- die Kennung deines Geräts (IDFA / IDFV), eine Werbe-ID oder eine andere App-übergreifende Kennung
- welche Knöpfe du antippst, welche Funktionen du nutzt oder wie lange du die App verwendest
- Absturzberichte. Panoply enthält keine Software anderer Anbieter dafür. Apples eigene Absturzberichte kannst du auf deinem Gerät unter Einstellungen → Datenschutz & Sicherheit → Analyse & Verbesserungen ein- oder ausschalten.

## 2. Zugriff auf deine Daten

Panoply bittet um Zugriff auf deine Fotomediathek in iOS:

- **Fotos auswählen.** Wenn du auf „Foto auswählen“ oder auf ein Werkzeug tippst, zeigt iOS seine eigene Fotoauswahl. Diese Auswahl entscheidet, welche Fotos zu sehen sind, nicht Panoply. Panoply erhält nur die Fotos, die du ausdrücklich auswählst. Mit eingeschränktem Zugriff sieht Panoply nur die Fotos, die du freigegeben hast.
- **Exporte sichern (Lesen und Schreiben).** Wenn du auf **Karussell exportieren**, **In Panoply-Album sichern** oder **Video exportieren** tippst, legt Panoply das Ergebnis in ein eigenes Album namens **„Panoply“** in deinen Fotos. Dafür braucht die App Lese- und Schreibzugriff, denn sie muss dieses Album in deiner Mediathek finden und wiederverwenden, statt jedes Mal ein neues anzulegen. Panoply nutzt den Zugriff **nur**, um das eigene Album zu finden und zu füllen. Andere Fotos in deiner Mediathek werden nicht geöffnet, durchsucht, erfasst oder übertragen. Gibst du nur eingeschränkten Zugriff, werden deine Exporte trotzdem gesichert, landen aber vielleicht nicht im Album.

Du kannst den Zugriff jederzeit in den iOS-Einstellungen unter Panoply zurücknehmen.

## 3. Speicherung auf dem Gerät

Panoply speichert Folgendes, und zwar nur auf deinem Gerät:

- Dein gewähltes Exportformat (JPEG oder PNG) in `UserDefaults`, damit die App es sich bis zum nächsten Start merkt. Es liegt im privaten Bereich der App und wird mit der App gelöscht.
- Die Kennung deines Panoply-Albums in `UserDefaults`, damit jeder Export im selben Album landet. Das ist ein Verweis, der nur auf dem Gerät etwas bedeutet, ebenfalls im privaten Bereich der App.
- Temporäre Dateien der Kacheln während des Exports im Ordner `tmp/` der App. iOS löscht sie automatisch, und sie verlassen den Bereich der App nie.

Panoply führt **keine** Datenbank, kein Verlaufsprotokoll und keine exportierbare Einstellungsdatei. Nichts, was Panoply speichert, verlässt dein Gerät.

## 4. Abos

Panoply bietet über den App Store von Apple ein freiwilliges **Premium**-Abo an, monatlich oder jährlich. Abos laufen vollständig über StoreKit von Apple:

- Die Zahlung findet zwischen dir und Apple statt. Panoply sieht weder deine Zahlungsart noch deine Rechnungsadresse noch die E-Mail-Adresse deiner Apple-ID.
- Ob du ein Abo hast, stellt StoreKit auf deinem Gerät fest. Panoply fragt „Hat diese Person Premium?“, und StoreKit antwortet direkt auf dem Gerät. Panoply fragt nie einen eigenen Server.
- **Käufe wiederherstellen** in den Einstellungen ruft Apples `AppTransaction.refresh()` auf. Die Anfrage geht von Apple zu Apple.

Kündigung und Erstattung laufen über deine Apple-ID, nicht über Panoply. „Abo kündigen“ in den Einstellungen öffnet Apples Seite für Abos (`https://apps.apple.com/account/subscriptions`).

## 5. SDKs anderer Anbieter

**Panoply enthält kein einziges SDK anderer Anbieter.** Die App verwendet nur:

- Frameworks von Apple: `SwiftUI`, `PhotosUI`, `Photos`, `ImageIO`, `CoreGraphics`, `StoreKit`, `Foundation`, `Observation`
- den Quellcode von Panoply selbst

Es gibt kein SDK für Analyse, Absturzberichte, Werbung, Attribution, Chat, Support oder A/B-Tests.

## 6. Netzwerk

Panoply stellt im normalen Betrieb keine Netzwerkanfragen. Das Zuschneiden läuft vollständig auf dem Gerät. Netzwerkverkehr im Zusammenhang mit der App gibt es nur hier:

- Anfragen an App Store und StoreKit, die Apples StoreKit auslöst, wenn du die Premium-Seite benutzt oder Käufe wiederherstellst. Panoply löst diese Anfragen nicht selbst aus, leitet sie nicht weiter und ändert sie nicht.
- automatische Hintergrundaktivität von iOS, etwa Hinweise auf App-Updates oder Apples Prüfung von Kaufbelegen. Panoply sieht davon nichts, darum kümmert sich allein das Betriebssystem.

## 7. Kinder

Panoply erhebt wissentlich von niemandem Daten, auch nicht von Kindern. Die App fragt nicht nach dem Alter, weil nichts erhoben oder verarbeitet wird, das eine Abfrage erfordern würde.

## 8. Änderungen dieser Erklärung

Sollte Panoply je eine Funktion bekommen, die eine Aussage in diesem Dokument ändert, etwa freiwillige Absturzberichte, denen du ausdrücklich zustimmen musst, wird diese Erklärung vorher angepasst. Dann ändert sich auch das Datum bei **Zuletzt geändert** oben auf der Seite.

Größere Änderungen stehen außerdem in den Versionshinweisen im App Store.

## 9. Kontakt

Fragen zu dieser Erklärung schickst du an **panoply@marcosbarbero.com**.

Die Adresse der englischen Erklärung lautet <https://marcosbarbero.github.io/docs/panoply/privacy-policy/>.
