Pregătirea calculatorului
=========================

Pregătirea corectă reduce riscul de pierdere a datelor și de probleme după instalare. Nu este necesar să modificați firmware-ul sau să formatați discul în această etapă.

Verificați caracteristicile calculatorului
------------------------------------------

Pentru un sistem Linux Mint modern, verificați dacă procesorul este compatibil cu arhitectura x86 pe 64 de biți (Intel sau AMD). Ca recomandare practică, 4 GB de memorie RAM și un SSD (unitate de stocare fără componente mecanice) reprezintă o configurație de bază rezonabilă, iar 8 GB RAM sau mai mult ajută la utilizarea mai multor file în browser și a mai multor aplicații simultan. Rezervați aproximativ 100 GB pentru o instalare cu aplicații și fișiere uzuale, dacă spațiul permite. Acestea sunt recomandări de utilizare, nu cerințele minime ale fiecărei versiuni.

În Windows deschideți Setări → Sistem → Despre pentru a vedea tipul procesorului și cantitatea de memorie RAM. În Linux folosiți ``lscpu`` și ``free -h``. Verificați capacitatea unității interne în Gestionare discuri (Windows) sau cu ``lsblk`` (Linux).

Cerințe de bază
---------------

Pentru edițiile standard, echipa Linux Mint indică 2 GB RAM (4 GB recomandați), 20 GB spațiu pe disc (100 GB recomandați) și rezoluție 1024 × 768. Acestea sunt cerințe orientative ale distribuției; un browser cu multe pagini deschise poate avea nevoie de mai multă memorie. Verificați cerințele versiunii alese pe pagina de descărcare.

În Windows, la **Setări → Sistem → Despre**, verificați câmpul Tip sistem (System type): expresia „procesor x64” indică un procesor compatibil cu imaginile standard. Un stick USB de 8 GB sau mai mare, un port USB funcțional și, de preferat, o conexiune la internet sunt utile pentru instalare.

Salvați datele și accesul la ele
--------------------------------

Copiați documentele, fotografiile, proiectele și exporturile aplicațiilor pe un disc extern. Verificați copia deschizând câteva fișiere direct de pe disc. Salvați cheile de recuperare BitLocker, parolele necesare, codurile de recuperare pentru conturi și licențele aplicațiilor. Dacă păstrați Windows, pregătiți și un mediu de recuperare, dacă este posibil.

Citiți :doc:`ghidul pentru copii de rezervă <backup>` pentru o metodă de organizare a copiilor. Nu păstrați singura copie pe discul pe care instalați Linux Mint.

Identificați discul de instalare
--------------------------------

Notați capacitatea și modelul discului destinat instalării. Deconectați unitățile externe care nu sunt necesare. În sesiunea live (sistemul pornit direct de pe stick, fără instalare) puteți folosi aplicația Discuri (Disks) sau comanda::

   lsblk -o NAME,SIZE,MODEL,TYPE,FSTYPE,MOUNTPOINTS

Comanda afișează informații, fără să modifice date. Discul poate avea numele ``sda`` sau ``nvme0n1``, iar partițiile apar sub el. Nu identificați discul de instalare doar după acest nume, deoarece ordinea dispozitivelor se poate schimba.

UEFI, BIOS și modul de pornire
------------------------------

UEFI și BIOS sunt tipuri de firmware (software integrat în calculator), care inițializează componentele și permit pornirea sistemului de operare. Acestea sunt separate de sistemul de operare Linux Mint. Pe calculatoarele moderne se folosește de obicei UEFI. Dacă păstrați Windows, verificați modul său de pornire prin ``msinfo32`` și porniți calculatorul de pe stick în același mod. Nu schimbați setările Secure Boot, RAID/RST sau AHCI fără un motiv verificat; pot afecta pornirea Windows sau accesul la date criptate. Detalii în articolul „:doc:`dual-boot`”.

Înainte de a începe
-------------------

* Conectați laptopul la alimentare.
* Pregătiți stickul USB și conexiunea la internet, dacă este disponibilă.
* Verificați că puteți accesa copiile de rezervă.
* Decideți dacă păstrați Windows sau dedicați întregul disc Linux Mint.

Dacă doriți să păstrați Windows, citiți articolul „:doc:`dual-boot`” înainte de instalare. În celelalte cazuri continuați cu articolul „:doc:`descarcare`”.
