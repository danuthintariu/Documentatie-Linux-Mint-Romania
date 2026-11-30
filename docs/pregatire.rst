Pregătirea calculatorului
=========================

Pregătirea corectă reduce riscul de pierdere a datelor și de probleme după instalare. Nu este necesar să modificați firmware-ul sau să formatați discul în această etapă.

Verificați resursele
--------------------

Pentru un sistem Linux Mint modern, urmăriți ca procesorul să accepte arhitectura de 64 de biți. Ca recomandare practică, 4 GB RAM și un SSD oferă un punct de pornire rezonabil, iar 8 GB RAM sau mai mult ajută la navigare cu multe file și aplicații. Rezervați aproximativ 100 GB pentru o instalare cu aplicații și fișiere uzuale, dacă spațiul permite. Acestea sunt recomandări de utilizare, nu cerințele minime ale fiecărei versiuni.

În Windows deschideți Setări → Sistem → Despre pentru procesor și RAM. În Linux folosiți ``lscpu`` și ``free -h``. Verificați capacitatea unității interne în Gestionare discuri (Windows) sau cu ``lsblk`` (Linux).

Salvați datele și accesul la ele
--------------------------------

Copiați documentele, fotografiile, proiectele și exporturile aplicațiilor pe un disc extern. Verificați copia deschizând câteva fișiere direct de pe disc. Salvați cheile de recuperare BitLocker, parolele necesare, codurile de recuperare pentru conturi și licențele aplicațiilor. Dacă păstrați Windows, pregătiți și un mediu de recuperare, dacă este posibil.

Citiți :doc:`backup` pentru o metodă de organizare a copiilor. Nu păstrați singura copie pe discul pe care instalați Linux Mint.

Identificați discul de instalare
--------------------------------

Notați capacitatea și modelul discului destinat instalării. Deconectați unitățile externe care nu sunt necesare. În sesiunea live puteți folosi aplicația Discuri (Disks) sau comanda::

   lsblk -o NAME,SIZE,MODEL,TYPE,FSTYPE,MOUNTPOINTS

Comanda afișează informații, fără să modifice date. Discul poate avea numele ``sda`` sau ``nvme0n1``, iar partițiile apar sub el. Nu deduceți destinația doar din acest nume, deoarece ordinea dispozitivelor se poate schimba.

Înainte de a începe
-------------------

* Conectați laptopul la alimentare.
* Pregătiți stickul USB și conexiunea la internet, dacă este disponibilă.
* Verificați că puteți accesa copiile de rezervă.
* Decideți dacă păstrați Windows sau dedicați întregul disc Linux Mint.

Pentru păstrarea Windows citiți :doc:`dual-boot` înainte de instalare. În celelalte cazuri continuați cu :doc:`descarcare`.
