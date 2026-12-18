Trecerea la o versiune nouă
===========================

Actualizările de securitate și ale aplicațiilor se instalează regulat conform :doc:`ghidului de actualizare a sistemului <actualizari>`. Trecerea la altă versiune a distribuției este o operațiune separată. Acest ghid se referă la Linux Mint bazat pe Ubuntu. Pentru LMDE, consultați :doc:`ghidul dedicat <lmde>`.

Identificați versiunea
----------------------

Deschideți terminalul și executați::

   cat /etc/linuxmint/info

Notați valoarea RELEASE. De exemplu, trecerea de la 22.2 la 22.3 este o actualizare în cadrul aceleiași serii; trecerile de la 21.3 la 22 sau de la 22.3 la 27 sunt actualizări majore. Nu presupuneți că puteți sări orice versiune.

Cum aflați dacă există o cale de actualizare
--------------------------------------------

Trecerea la o versiune mai nouă nu este același lucru cu actualizarea aplicațiilor. Înainte de orice operațiune majoră, verificați versiunea de plecare și cea de destinație în `lista oficială a căilor de actualizare <https://linuxmint-user-guide.readthedocs.io/en/latest/upgrade.html>`_. Nu există o singură comandă valabilă pentru toate versiunile. Pentru seria 22.x se poate trece de la 22, 22.1 sau 22.2 la 22.3, apoi de la 22.3 la 27. Pentru LMDE procedura este separată. Nu folosiți ``do-release-upgrade`` destinat Ubuntu și nu schimbați manual numele distribuției în depozite.

Pregătiți sistemul
------------------

* Actualizați toate pachetele existente din Administratorul de actualizări și reporniți dacă este necesar.
* Creați un instantaneu cu :doc:`Timeshift <timeshift>` și o :doc:`copie de rezervă <backup>` a datelor personale, păstrată separat.
* Verificați spațiul disponibil cu ``df -h`` și conectați laptopul la alimentare.
* Dacă ați adăugat depozite suplimentare PPA (Personal Package Archive), drivere sau pachete externe, notați-le. Instrumentul de trecere la o versiune nouă poate solicita dezactivarea lor sau înlocuirea unor pachete externe cu versiunile din depozitele distribuției.

.. _upgrade-27:

Actualizarea majoră de la Linux Mint 22.3 la 27
-----------------------------------------------

Această procedură este destinată exclusiv versiunii 22.3 „Zena”. Dacă utilizați 22, 22.1 sau 22.2, actualizați mai întâi la 22.3 conform secțiunii următoare. Nu porniți o actualizare de la LMDE folosind aceste comenzi.

După pregătirea sistemului, actualizați lista de pachete și instalați Mint Upgrade::

   sudo apt update
   sudo apt install mintupgrade
   apt version mintupgrade

.. important::

   Pentru Linux Mint 27, instrumentul mintupgrade trebuie să aibă versiunea **2026.12.17.1 sau mai nouă**. Dacă versiunea afișată este mai veche sau pachetul nu este disponibil, nu continuați. Așteptați sincronizarea serverului sau selectați serverul oficial implicit din Surse software (packages.linuxmint.com), actualizați lista pachetelor și verificați din nou.

Porniți instrumentul::

   sudo mintupgrade

Parcurgeți verificările și urmați mesajele afișate de asistent. Acesta verifică starea pachetelor, spațiul liber și existența unui instantaneu de sistem. Actualizarea poate dura câteva ore. Nu întrerupeți alimentarea, conexiunea sau procesul și nu forțați trecerea peste o eroare raportată.

După confirmarea finalizării cu succes, eliminați instrumentul și reporniți::

   sudo apt remove mintupgrade
   sudo reboot

Verificați noua versiune cu ``cat /etc/linuxmint/info``. Dacă sistemul nu pornește, porniți de pe un stick Linux Mint 27 și consultați opțiunile de reparare a pornirii sau restaurare Timeshift prezentate în ghidul oficial. În cazul aplicațiilor care nu mai funcționează, nu eliminați pachete la întâmplare; verificați notele oficiale și solicitați ajutor dacă este necesar.

Procedura și cerința de versiune a instrumentului provin din `ghidul oficial de actualizare la Linux Mint 27 <https://linuxmint-user-guide.readthedocs.io/en/latest/upgrade-to-mint-27.html>`_. Citiți și notele acestuia despre fișierele de configurare, Wine și componentele vechi care pot rămâne instalate. Nu a fost efectuată o testare practică integrală a actualizării în cadrul acestei revizii.

Actualizarea în cadrul aceleiași serii
--------------------------------------

De exemplu, pentru trecerea de la 22.2 la 22.3:

1. Deschideți Administratorul de actualizări și apăsați Reîncarcă (Refresh).
2. Instalați actualizările disponibile, inclusiv cele pentru manager și pachetul care conține informațiile despre versiunile disponibile.
3. În meniul Editare (Edit), căutați opțiunea de actualizare la noua versiune. Aceasta apare numai dacă există o cale de actualizare disponibilă pentru versiunea instalată.
4. Porniți asistentul, citiți rezumatul și urmați verificările. Nu opriți calculatorul până la finalizare.
5. Reporniți și verificați versiunea cu comanda de mai sus.

Înainte de confirmare, citiți informațiile despre versiunea la care doriți să treceți. Dacă asistentul vă întreabă dacă doriți să păstrați sau să înlocuiți un fișier de configurare modificat de dumneavoastră, examinați diferențele sau cereți ajutor; nu răspundeți automat dacă nu cunoașteți consecințele.

Dacă opțiunea nu apare, nu modificați manual depozitele. Asigurați-vă că ați instalat toate actualizările și verificați dacă această cale este disponibilă pentru versiunea dumneavoastră. Cereți ajutor dacă opțiunea ar trebui să existe, dar lipsește.

Actualizarea majoră: exemplu de la 21.3 la 22
---------------------------------------------

Pentru această cale de actualizare este disponibil instrumentul grafic Mint Upgrade. Dacă aveți Linux Mint 21 sau 21.1/21.2, treceți mai întâi la 21.3 prin Administratorul de actualizări. Nu utilizați exemplul pentru alte căi de actualizare sau pentru LMDE fără confirmarea compatibilității.

După pregătire executați în terminal::

   sudo apt update
   sudo apt install mintupgrade
   sudo mintupgrade

Instrumentul verifică sistemul, spațiul, pachetele și eventualele conflicte. Citiți fiecare mesaj și rezolvați problemele semnalate înainte de continuare. Nu forțați eliminarea unor pachete de sistem prin comenzi găsite la întâmplare. După ce instrumentul confirmă finalizarea cu succes, puteți dezinstala instrumentul și reporni calculatorul::

   sudo apt remove mintupgrade
   sudo reboot

Acesta este un exemplu pentru calea de actualizare indicată, nu o comandă universală pentru actualizarea tuturor versiunilor. Dacă nu există o cale de actualizare confirmată pentru sistemul dumneavoastră, o instalare curată după salvarea datelor este alternativa descrisă în :doc:`ghidul de instalare <instalare>`.

După actualizare
----------------

Verificați versiunea, rețeaua, sunetul, imprimanta și aplicațiile esențiale. Deschideți Administratorul de actualizări și instalați corecțiile disponibile. Dacă aveți probleme de pornire sau de funcționare, folosiți instantaneul realizat înainte de actualizare conform :doc:`ghidului Timeshift <timeshift>` sau cereți ajutor pe forum. Păstrați copiile de rezervă ale datelor importante și după ce ați verificat funcționarea sistemului.
