Trecerea la o versiune nouă
===========================

Actualizările de securitate și ale aplicațiilor se instalează regulat conform :doc:`ghidului de actualizare a sistemului <actualizari>`. Trecerea la altă versiune a distribuției este o operațiune separată. Acest ghid se referă la Linux Mint bazat pe Ubuntu. Pentru LMDE, consultați :doc:`ghidul dedicat <lmde>`.

Identificați versiunea
----------------------

Deschideți terminalul și executați::

   cat /etc/linuxmint/info

Notați valoarea RELEASE. De exemplu, trecerea de la 22.2 la 22.3 este o actualizare în cadrul aceleiași serii; trecerea de la 21.3 la 22 este o actualizare majoră. Nu presupuneți că puteți sări orice versiune.

Cum aflați dacă există o cale de actualizare
--------------------------------------------

Trecerea la o versiune mai nouă nu este același lucru cu actualizarea aplicațiilor. Înainte de orice operațiune majoră, verificați versiunea de plecare și cea de destinație în `lista oficială a căilor de actualizare <https://linuxmint-user-guide.readthedocs.io/en/latest/upgrade.html>`_. Nu există o singură comandă valabilă pentru toate versiunile. De exemplu, pentru seria 22.x, trecerea de la 22, 22.1 sau 22.2 la 22.3 este documentată de echipa Linux Mint. Pentru LMDE procedura este separată. Nu folosiți ``do-release-upgrade`` destinat Ubuntu și nu schimbați manual numele distribuției în depozite.

Pregătiți sistemul
------------------

* Actualizați toate pachetele existente din Administratorul de actualizări și reporniți dacă este necesar.
* Creați un instantaneu cu :doc:`Timeshift <timeshift>` și o :doc:`copie de rezervă <backup>` a datelor personale, păstrată separat.
* Verificați spațiul disponibil cu ``df -h`` și conectați laptopul la alimentare.
* Dacă ați adăugat depozite suplimentare PPA (Personal Package Archive), drivere sau pachete externe, notați-le. Instrumentul de trecere la o versiune nouă poate solicita dezactivarea lor sau înlocuirea unor pachete externe cu versiunile din depozitele distribuției.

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
