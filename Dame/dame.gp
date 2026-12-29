##############################################################################
#
#  PROJEKT:   Dame 1.1.3 fuer FreeGEOS
#  DATEI:     dame.gp  -  Geode-Parameter fuer den GLUE-Linker
#
##############################################################################

name     dame.app
longname "Dame"

# Kennung DAME mit eigener Hersteller-ID 16506 (Programm und Icon)
tokenchars "DAME"
tokenid    16506

type   appl, process, single
class  DMProcessClass
appobj DMApp

heapspace 8500
# Der Prozess-Thread denkt fuer den Computer nach und ruft sich dabei bis zu
# 26-mal selbst auf (Search in dmregel.goh)
stack     8000

library geos
library ui
library ansic
library sound

resource AppResource  ui-object
resource Interface    ui-object
# Das Spielfeld laeuft im UI-Thread; der Prozess-Thread spielt die Klaenge
# und rechnet fuer den Computer.
resource Content      ui-object
resource ICONRESOURCE ui-object
resource StringsUI    lmem read-only shared
# Bilder, erzeugt von tools/make_sprites.py (Namen siehe dmsprite.goh).
# Die Zeilen zwischen den Marken schreibt das Werkzeug selbst.
# >>> Bilder
resource SprA00       lmem read-only shared
resource SprA01       lmem read-only shared
resource SprA02       lmem read-only shared
resource SprA03       lmem read-only shared
resource SprA04       lmem read-only shared
resource SprA05       lmem read-only shared
resource SprA10       lmem read-only shared
resource SprA11       lmem read-only shared
resource SprA12       lmem read-only shared
resource SprA13       lmem read-only shared
resource SprA14       lmem read-only shared
resource SprA15       lmem read-only shared
resource SprA16       lmem read-only shared
resource SprA17       lmem read-only shared
resource SprA18       lmem read-only shared
resource SprA19       lmem read-only shared
resource SprA20       lmem read-only shared
resource SprA21       lmem read-only shared
resource SprA22       lmem read-only shared
resource SprA23       lmem read-only shared
resource SprA24       lmem read-only shared
resource SprA25       lmem read-only shared
resource SprA26       lmem read-only shared
resource SprA27       lmem read-only shared
resource SprA28       lmem read-only shared
resource SprA29       lmem read-only shared
resource SprA210      lmem read-only shared
resource SprA211      lmem read-only shared
resource SprA212      lmem read-only shared
resource SprA213      lmem read-only shared
resource SprA214      lmem read-only shared
resource SprA30       lmem read-only shared
resource SprA31       lmem read-only shared
resource SprA32       lmem read-only shared
resource SprA33       lmem read-only shared
resource SprA34       lmem read-only shared
resource SprA35       lmem read-only shared
resource SprA36       lmem read-only shared
resource SprA37       lmem read-only shared
resource SprA38       lmem read-only shared
resource SprA39       lmem read-only shared
resource SprA310      lmem read-only shared
resource SprA311      lmem read-only shared
resource SprA312      lmem read-only shared
resource SprA313      lmem read-only shared
resource SprA314      lmem read-only shared
resource SprA315      lmem read-only shared
resource SprA316      lmem read-only shared
resource SprA317      lmem read-only shared
resource SprA318      lmem read-only shared
resource SprA319      lmem read-only shared
resource SprA320      lmem read-only shared
resource SprA321      lmem read-only shared
resource SprB00       lmem read-only shared
resource SprB01       lmem read-only shared
resource SprB02       lmem read-only shared
resource SprB03       lmem read-only shared
resource SprB04       lmem read-only shared
resource SprB05       lmem read-only shared
resource SprB06       lmem read-only shared
resource SprB07       lmem read-only shared
resource SprB10       lmem read-only shared
resource SprB11       lmem read-only shared
resource SprB12       lmem read-only shared
resource SprB13       lmem read-only shared
resource SprB14       lmem read-only shared
resource SprB15       lmem read-only shared
resource SprB16       lmem read-only shared
resource SprB17       lmem read-only shared
resource SprB18       lmem read-only shared
resource SprB19       lmem read-only shared
resource SprTexWood   lmem read-only shared
resource SprTexGrass  lmem read-only shared
# <<< Bilder
resource RuleCode     code read-only shared
resource DrawCode     code read-only shared
resource HudCode      code read-only shared
resource MoveCode     code read-only shared
resource LogicCode    code read-only shared
resource DatCode      code read-only shared

export DMAppClass
export DMContentClass
export DMFieldClass
