Trecerea la o versiune nouă
===========================

Actualizările de securitate și ale aplicațiilor se instalează regulat conform :doc:`actualizari`. Trecerea la altă versiune a distribuției este o operațiune separată. Acest ghid se referă la Linux Mint bazat pe Ubuntu, nu la LMDE.

Identificați versiunea
----------------------

Deschideți terminalul și executați::

   cat /etc/linuxmint/info

Notați valoarea RELEASE. De exemplu, trecerea de la 22.2 la 22.3 este o actualizare în cadrul aceleiași serii; trecerea de la 21.3 la 22 este o actualizare majoră. Nu presupuneți că puteți sări orice versiune.

Cum aflați dacă există o cale de actualizare
--------------------------------------------

Trecerea la o versiune mai nouă nu este același lucru cu actualizarea aplicațiilor. Înainte de orice operațiune majoră, verificați versiunea de plecare și cea de destinație în `lista oficială de trasee <https://linuxmint-user-guide.readthedocs.io/en/latest/upgrade.html>`_. Nu există o singură comandă valabilă pentru toate versiunile. De exemplu, pentru seria 22.x, trecerea de la 22, 22.1 sau 22.2 la 22.3 este documentată de echipa Linux Mint. Pentru LMDE procedura este separată. Nu folosiți ``do-release-upgrade`` destinat Ubuntu și nu schimbați manual numele distribuției în depozite.

Pregătiți sistemul
------------------

* Actualizați toate pachetele existente din Managerul de actualizări și reporniți dacă este necesar.
* Creați un instantaneu :doc:`timeshift` și o :doc:`copie de rezervă <backup>` a datelor personale, păstrată separat.
* Verificați spațiul disponibil cu ``df -h`` și conectați laptopul la alimentare.
* Dacă ați instalat depozite PPA, drivere sau pachete externe, notați-le. Instrumentul de upgrade poate solicita dezactivarea lor sau revenirea unor pachete la versiunile distribuției.

Actualizarea în cadrul aceleiași serii
--------------------------------------

De exemplu, pentru trecerea de la 22.2 la 22.3:

1. Deschideți Managerul de actualizări și apăsați Refresh (Reîmprospătează).
2. Instalați actualizările disponibile, inclusiv cele pentru manager și informațiile de upgrade.
3. În meniul Edit (Editare), căutați opțiunea de actualizare la noua versiune. Aceasta apare numai pentru un traseu oferit sistemului instalat.
4. Porniți asistentul, citiți rezumatul și urmați verificările. Nu opriți calculatorul până la finalizare.
5. Reporniți și verificați versiunea cu comanda de mai sus.

Înainte de confirmare, citiți informațiile despre versiunea țintă. Dacă asistentul vă întreabă dacă doriți să păstrați sau să înlocuiți un fișier de configurare modificat de dumneavoastră, examinați diferențele sau cereți ajutor; nu răspundeți automat dacă nu cunoașteți consecințele.

Dacă opțiunea nu apare, nu modificați manual depozitele. Verificați că aveți toate actualizările și că traseul este disponibil pentru versiunea dumneavoastră. Cereți ajutor dacă opțiunea ar trebui să existe, dar lipsește.

Actualizarea majoră: exemplu de la 21.3 la 22
---------------------------------------------

Pentru acest traseu este disponibil instrumentul grafic Mint Upgrade. Dacă aveți Linux Mint 21 sau 21.1/21.2, treceți mai întâi la 21.3 prin Managerul de actualizări. Nu utilizați exemplul pentru alte trasee sau pentru LMDE fără confirmarea compatibilității.

După pregătire executați în terminal::

   sudo apt update
   sudo apt install mintupgrade
   sudo mintupgrade

Instrumentul verifică sistemul, spațiul, pachetele și eventualele conflicte. Citiți fiecare mesaj și rezolvați problemele semnalate înainte de continuare. Nu forțați eliminarea unor pachete de sistem prin comenzi găsite la întâmplare. Așteptați confirmarea de finalizare. După succes puteți elimina instrumentul și reporni::

   sudo apt remove mintupgrade
   sudo reboot

Acesta este un exemplu pentru traseul specificat, nu o comandă universală pentru actualizarea tuturor versiunilor. Dacă nu există un traseu confirmat pentru sistemul dumneavoastră, o instalare curată după salvarea datelor este alternativa descrisă în :doc:`instalare`.

După actualizare
----------------

Verificați versiunea, rețeaua, sunetul, imprimanta și aplicațiile esențiale. Deschideți Managerul de actualizări și instalați corecțiile disponibile. Dacă aveți probleme de pornire sau de funcționare, folosiți instantaneul realizat înainte de actualizare conform :doc:`timeshift` sau cereți ajutor pe forum. Nu ștergeți copiile de rezervă până când ați verificat sistemul.
