Depanare și solicitarea de ajutor
=================================

Nu reinstalați Linux Mint la prima problemă. În multe cazuri, informațiile de diagnostic permit identificarea cauzei fără pierderea setărilor sau a datelor.

Dacă sistemul nu pornește
-------------------------

Scoateți stickul de instalare și dispozitivele externe inutile. Verificați meniul de pornire UEFI și alegeți discul instalat sau intrarea Linux Mint (uneori numită ubuntu). Dacă apare GRUB, încercați Advanced options for Linux Mint și selectați un nucleu anterior, dacă este disponibil, mai ales dacă problema a apărut după o actualizare. Nu ștergeți intrările de pornire și nu formatați partițiile.

Dacă sistemul nu pornește deloc, porniți de pe stick conform :doc:`usb`. Verificați dacă datele sunt accesibile și salvați-le separat înaintea operațiunilor de reparare. Dacă aveți un instantaneu, consultați :doc:`timeshift`. Nu confirmați repararea partițiilor sau instalarea unui sistem nou dacă nu sunteți sigur care este discul corect.

UEFI pornește direct Windows
----------------------------

Porniți din meniul temporar al calculatorului și căutați intrarea ``ubuntu`` sau Linux Mint. Pe un sistem UEFI, comanda ``sudo efibootmgr`` executată în sesiunea live pornită în UEFI afișează intrările și ordinea de pornire (BootOrder). Este o verificare, nu modifică ordinea. Dacă intrarea corectă funcționează, puteți schimba ordinea din setările UEFI ale calculatorului, punând Linux Mint înainte de Windows Boot Manager. Nu ștergeți intrări. Dacă intrarea lipsește, publicați rezultatul comenzii pe forum înainte de a încerca reinstalarea încărcătorului de pornire.

Eroare Secure Boot Violation
----------------------------

.. figure:: images/secureboot-violation.jpg
   :alt: Exemplu de mesaj Secure Boot Violation
   :align: center

   Mesajul poate diferi în funcție de producător.

Secure Boot verifică semnăturile componentelor de pornire. Dacă sistemul nu pornește, notați eroarea și verificați dacă apare înainte sau după instalare. Verificați mai întâi ISO și încercați un mediu de instalare actual, verificat. Un driver suplimentar poate necesita înregistrarea unei chei MOK. Dacă luați în calcul dezactivarea Secure Boot în UEFI, verificați efectele asupra Windows și salvați cheia de recuperare BitLocker înainte de modificare. Nu dezactivați protecția ca pas implicit și nu reinstalați fără copii de rezervă.

Dacă meniul GRUB este ascuns, pe multe calculatoare poate fi afișat ținând apăsată tasta Shift în modul BIOS sau apăsând repetat Esc imediat după ecranul firmware în UEFI. Din Advanced options puteți alege un nucleu anterior sau Recovery mode, dacă este disponibil. Nu folosiți opțiuni de reparare pe care nu le înțelegeți.

Dacă sistemul pornește, dar o funcție nu lucrează
-------------------------------------------------

Pentru rețea urmați :doc:`wifi`, pentru sunet :doc:`sunet`, pentru drivere :doc:`drivere` și pentru imprimante :doc:`imprimante`. Testați o singură modificare odată, pentru a putea identifica ce a rezolvat problema.

Informații utile pentru diagnostic
----------------------------------

Deschideți terminalul și executați::

   inxi -Fz
   uname -r
   df -h
   journalctl -b -p warning --no-pager

Prima comandă oferă un rezumat hardware și software; opțiunea -z filtrează anumite informații sensibile, dar nu înlocuiește verificarea manuală. Ultima comandă afișează avertismentele și erorile de la pornirea curentă, nu toate mesajele sunt probleme care necesită reparație. Nu publicați parole, tokenuri, chei, date personale, adrese publice sau jurnale integrale fără verificare.

Cum formulați întrebarea pe forum
---------------------------------

Accesați `forumul Linux Mint România <https://forums.linux-mint.ro/>`_. Căutați dacă există deja o soluție și, dacă nu, deschideți un subiect cu titlu clar, de exemplu «Adaptorul Wi-Fi nu apare după actualizare». Includeți:

* versiunea și ediția Linux Mint;
* modelul componentei afectate;
* ce încercați să faceți și ce se întâmplă în loc;
* când a început problema și ce ați schimbat înainte;
* rezultatele testelor și mesajele exacte de eroare, fără informații sensibile.

Păstrați discuția într-un singur subiect. Dacă ați găsit rezolvarea, publicați și pașii care au funcționat, pentru ca următorul utilizator să poată beneficia de ei.
