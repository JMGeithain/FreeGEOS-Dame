# Dame für FreeGEOS

**Version 1.1.3 (29. Dezember 2026):** Ursache der Schraffur/Diagonale beim wiederholten Info-Öffnen behoben: Der GString des Info-Logos fehlte die Endemarke `GSEndString()` (die Programmsymbole hatten sie schon). Minimal-App unter ISUI 1280×1024: ohne Endemarke 8/8 Varianten mit Artefakten ab dem 2. Öffnen, mit Endemarke zweimal 5× pixelgleich sauber, Logo sichtbar und transparent. Nur diese eine Zeile im Logo plus Versionsnummer geändert, sonst unverändert. Lokal, nichts hochgeladen; Johannes' Retest entscheidet.

Das Brettspiel Dame auf einer Waldwiese. Igel (Weiß) und Fuchs (Rot) sitzen am
Brett und fiebern mit: Sie schauen den Steinen nach, jubeln, schmollen, grübeln
und schlafen ein, wenn es zu lange dauert. Jede Seite spielt ein Mensch oder der
Computer.

![Spiel in FreeGEOS](bilder/dame.gif)

| 1024 x 768 | VGA 640 x 480, 16 Farben |
|---|---|
| ![1024 x 768](bilder/spiel.png) | ![VGA](bilder/vga-16-farben.png) |

## Installation

`fertig/dame.geo` in den Ordner `WORLD` kopieren und **Dame** öffnen.
`dameec.geo` ist die Fehlerprüf-Version.
`fertig/DAMEH.000` (»Dame Hilfe«) in den Ordner `USERDATA\HELP` kopieren;
F1 oder das Fragezeichen in der Titelleiste öffnet die Hilfe. Nur eine
Sprachfassung mit demselben Langnamen darf dort liegen.

## Bedienung

| Eingabe | Wirkung |
|---|---|
| Klick auf einen Stein, dann auf ein Zielfeld | ziehen; oder den Stein mit der Maus hinüberziehen |
| Pfeiltasten, Leertaste oder Eingabe | Feld auswählen, Stein nehmen und setzen |
| Esc | Stein wieder absetzen |
| Z, Rücktaste | Zug zurücknehmen |
| H | Tipp |
| D | Brett drehen |
| N, F2 | neues Spiel: Namen, Mensch oder Computer, Spielstärke, Regeln |
| V | volle Fenstergröße ein / aus |
| F1, Fragezeichen | Hilfe öffnen |
| T | Töne ein / aus |

Steine mit goldenem Rand können ziehen, goldene Flecken sind mögliche Ziele. Bei
mehreren Sprüngen genügt ein Klick auf das letzte Feld. Ein angefangenes Spiel
wird beim Beenden gesichert und beim nächsten Start fortgesetzt.

## Regeln

- Steine ziehen ein Feld schräg vorwärts und schlagen nur vorwärts.
- Wer schlagen kann, muss schlagen; mit welchem Stein, ist frei.
- Auf der letzten Reihe wird ein Stein zur Dame. Sie zieht beliebig weit in alle
  Richtungen und landet beim Schlagen direkt hinter dem geschlagenen Stein.
- Wer nicht mehr ziehen kann, hat verloren. Nach 50 Damenzügen ohne Schlagen ist
  das Spiel unentschieden.
- Weiß beginnt.

Im Dialog *Neues Spiel* lässt sich wählen, dass die Dame nur ein Feld weit zieht
(wie beim englischen Checkers) und dass kein Schlagzwang gilt.

Der Computer hat fünf Stärken von kinderleicht bis meisterhaft (bis zu 9 Sekunden
Bedenkzeit).

*Optionen*: Töne, mögliche Züge zeigen, Käfer und Schmetterling, kurze Animation,
16 oder viele Farben. Spielstand steht in `USERDATA\DAME.DAT`, die Optionen in `GEOS.INI` unter `[Dame]`.

## Quelltext

| Datei | Inhalt |
|---|---|
| `dame.goc` | Klassen, Menüs, Dialoge, Zustand, Nachrichten – **hier anfangen** |
| `dmlogik.goh` | Spielablauf und Eingaben |
| `dmbeweg.goh` | alles, was sich bewegt: Steine, Tiere, Krone, Konfetti |
| `dmregel.goh` | Regeln und Computergegner |
| `dmbild.goh` | Wiese, Brett und was sich darauf geändert hat |
| `dmtafel.goh` | Leiste, Knöpfe, Schilder, Tafel |
| `dmmal.goh`, `dmasm.h` | Bilder im Speicher zusammensetzen |
| `dmton.goh` | Klänge |
| `dmsprite.goh` | alle Bilder, erzeugt von `tools/make_sprites.py` |
| `dmicon.goh` | Programmsymbol, erzeugt von `tools/make_icon.py` |
| `datei.goh` | Datenblöcke in `USERDATA\DAME.DAT`; in mehreren Programmen gleich |

Der Computer sucht seinen Zug im Prozess-Thread mit niedriger Priorität
(Alpha-Beta-Suche); derweil läuft im UI-Thread die Animation weiter.

Alle Texte liegen in Ressourcen und lassen sich im ResEdit übersetzen. Meldungen
und Schilder benutzen die Systemschrift. Kennung `DAME`, Hersteller-ID 16506.

## Bauen

```
copy Dame %LOCAL_ROOT%\Appl\Dame
cd %LOCAL_ROOT%\Appl\Dame
mkmf
pmake depend
pmake dameec.geo
pmake dame.geo
```

Regeln auf dem PC prüfen: `gcc -O2 -w tools/pruefe_regeln.c -o pruefe && ./pruefe`

## Geprüft

In FreeGEOS (CI-latest, Dezember 2026) unter DOSBox 0.74 mit 60 000 Zyklen:
1024 x 768 und 800 x 600 mit 64K Farben, 1280 x 1024 mit 256 Farben, VGA
640 x 480 mit 16 Farben. Auf dem Fehlerprüf-Kernel: ein ganzes Spiel Computer
gegen Computer, Maus und Tastatur, Zurücknehmen, Tipp, Beenden mitten im
Nachdenken und Fortsetzen. Die Zugzahlen ab der Grundstellung stimmen bis zum
achten Halbzug mit den bekannten überein. Die Klänge sind
angehört und in Ordnung.

## Änderungen

- 1.1.1 (26. Dezember 2026): Echte GeoWrite-Hilfe `fertig/DAMEH.000`
  (»Dame Hilfe«, Berkeley-Systemschrift, aus `hilfe/HILFE-VORSCHLAG.TXT`
  erzeugt, gehört nach `USERDATA\HELP`). F1 löst die Hilfe nicht mehr selbst
  per `HelpSendHelpNotification()` aus – diese Routine alloziert zuerst ihren
  Block (bewegliche Ressourcen können dabei wandern) und kopiert die
  Text-Literale erst danach über die alten Zeiger, was bei GeoWeihnacht 1.3
  mit KR-09 abstürzte, sobald die Hilfedatei installiert war. F1 geht jetzt
  als `MSG_META_BRING_UP_HELP` ans Hauptfenster, und die Oberfläche öffnet
  die Hilfe über `ATTR_GEN_HELP_FILE` (Programmobjekt) und
  `ATTR_GEN_HELP_CONTEXT "TOC"` (Hauptfenster und Ansicht) – derselbe Weg
  wie der Fragezeichen-Knopf, kein Doppel-Öffnen. Nur lokal gebaut und in
  Basebox geprüft (`bilder/hilfe.png`, farbkorrigiert), noch nicht
  hochgeladen; Johannes' Retest steht aus.
- 1.1: Spielstand steht nicht mehr in der `GEOS.INI`, sondern in `USERDATA\DAME.DAT`. Die
  `GEOS.INI` darf höchstens 25 000 Bytes groß werden, sonst startet FreeGEOS nicht.
  Alte Einträge ziehen beim ersten Start von selbst um.

## Version 1.1.2 (28. Dezember 2026)

Info-Fenster ergänzt: „Programmiert mit Hilfe von KI (Muse, ChatGPT und Claude)“. Übrige Info-Inhalte, Logo und ESC/OK unverändert; nur die Patch-Version ist erhöht. Noch nicht hochgeladen; Johannes’ Retest steht aus.

2026 © Johannes Möller, Syhra – Apache-Lizenz 2.0
