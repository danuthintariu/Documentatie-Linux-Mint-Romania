Instantanee și restaurare cu Timeshift
======================================

Timeshift creează instantanee, adică păstrează starea fișierelor de sistem la un anumit moment pentru a permite restaurarea lor ulterior. Dacă o actualizare sau o modificare provoacă probleme, puteți reveni la o stare anterioară fără să reinstalați întregul sistem.

.. important::

   Timeshift nu este o copie de rezervă pentru fotografii și documente. În configurația implicită, datele personale sunt excluse. Configurați separat :doc:`copiile de rezervă ale datelor personale <backup>`.

1. Alegeți tipul de instantaneu
-------------------------------

Deschideți meniul Linux Mint, căutați **Timeshift** și introduceți parola de administrator. La prima pornire apare asistentul de configurare. Alegeți RSYNC (copierea fișierelor de sistem) pentru o instalare obișnuită pe ext4. Modul BTRFS este destinat unei instalări cu sistemul de fișiere Btrfs și o structură compatibilă de subvolume; nu convertiți discul doar pentru a-l activa.

.. note::

   Capturile din acest articol sunt ilustrative, preluate din ghidul oficial. Aspectul și denumirile pot varia în funcție de versiune și limbă.

.. figure:: images/timeshift-1.png
   :alt: Selectarea tipului de instantaneu
   :align: center

   Selectarea tipului de instantaneu.

2. Alegeți destinația
---------------------

Selectați un volum compatibil cu suficient spațiu. Pentru RSYNC, preferați un disc separat cu sistem de fișiere Linux compatibil. Verificați modelul, capacitatea și spațiul liber. Nu formatați un disc care conține date importante. Un instantaneu păstrat pe același disc poate ajuta la restaurarea sistemului după o actualizare nereușită, dar se poate pierde dacă discul se defectează.

.. figure:: images/timeshift-2.png
   :alt: Selectarea volumului pentru stocarea instantaneelor
   :align: center

   Selectarea volumului pentru stocarea instantaneelor.

3. Configurați frecvența
------------------------

Alegeți o frecvență potrivită utilizării, de exemplu, păstrarea ultimelor trei instantanee zilnice și a ultimelor două instantanee săptămânale. Este un punct de pornire, nu o cerință; ajustați în funcție de spațiu și utilizare. În secțiunea dedicată utilizatorilor, păstrați datele personale excluse din instantanee, dacă aveți o copie separată a acestora.

.. figure:: images/timeshift-3.png
   :alt: Alegerea frecvenței și numărului de instantanee păstrate
   :align: center

   Alegerea frecvenței și numărului de instantanee păstrate.

Puteți folosi instantanee automate zilnice și la pornire, dacă spațiul permite. Păstrați și un instantaneu realizat manual înainte de o schimbare majoră. În cazul RSYNC, instantaneele ulterioare pot economisi spațiu prin partajarea fișierelor neschimbate; spațiul total ocupat nu este neapărat egal cu dimensiunea primului instantaneu înmulțită cu numărul de instantanee. Verificați periodic spațiul disponibil și folosiți interfața Timeshift pentru ștergerea instantaneelor vechi.

4. Creați primul instantaneu
----------------------------

Finalizați asistentul, apoi apăsați **Creează** (Create). Așteptați terminarea operațiunii. În lista principală trebuie să apară un instantaneu cu data curentă. Creați unul și înainte de schimbări importante de drivere sau de versiune.

.. figure:: images/timeshift-4.png
   :alt: Lista instantaneelor și comenzile de creare și restaurare
   :align: center

   Lista instantaneelor și comenzile de creare și restaurare.

Restaurarea după o problemă
---------------------------

Dacă Linux Mint pornește, deschideți Timeshift și selectați un instantaneu realizat înainte de apariția problemei. Salvați separat fișierele create între timp, în special dacă ați inclus directoare personale în instantanee. Apăsați Restaurează (Restore), verificați discul pe care va fi restaurat sistemul, partiția de sistem și rezumatul modificărilor. Nu modificați opțiunile încărcătorului de pornire GRUB fără motiv. Confirmați numai dacă destinația este corectă, așteptați terminarea și reporniți dacă este necesar.

Dacă sistemul nu pornește, folosiți stickul Linux Mint pentru o sesiune live. Deschideți Timeshift, dacă este disponibil, și selectați volumul care conține instantaneele. Alegeți un instantaneu funcțional, verificați atent partiția rădăcină a instalării existente și eventualele partiții separate. Dacă nu le puteți identifica, opriți restaurarea și cereți ajutor; o destinație greșită poate modifica alt sistem.

După restaurare, verificați dacă problema a dispărut și dacă datele personale sunt accesibile. Nu ștergeți imediat toate celelalte instantanee.
