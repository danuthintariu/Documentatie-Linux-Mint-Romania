Depanare și solicitarea de ajutor
=================================

Nu reinstalați Linux Mint la prima problemă. În multe cazuri, informațiile de diagnostic permit identificarea cauzei fără pierderea setărilor sau a datelor.

Dacă sistemul nu pornește
-------------------------

Scoateți stickul de instalare și dispozitivele externe inutile. Verificați meniul de pornire UEFI și selectați discul pe care este instalat Linux Mint sau intrarea de pornire a sistemului (uneori numită ubuntu). Dacă apare meniul GRUB (programul de pornire a sistemului), încercați Opțiuni avansate pentru Linux Mint (Advanced options for Linux Mint) și selectați un nucleu anterior, dacă este disponibil, mai ales dacă problema a apărut după o actualizare. Nu ștergeți intrările de pornire și nu formatați partițiile.

Dacă sistemul nu pornește deloc, porniți de pe stick conform :doc:`ghidului de creare a stickului USB <usb>`. Verificați dacă datele sunt accesibile și salvați-le separat înainte de a încerca repararea sistemului. Dacă aveți un instantaneu, consultați articolul „:doc:`timeshift`”. Nu confirmați repararea partițiilor sau instalarea unui sistem nou dacă nu puteți identifica discul corect.

Calculatorul pornește direct în Windows (UEFI)
----------------------------------------------

Deschideți meniul temporar de pornire al calculatorului și căutați intrarea ``ubuntu`` sau Linux Mint. Pe un sistem UEFI, comanda ``sudo efibootmgr`` executată în sesiunea live pornită în UEFI afișează intrările și ordinea de pornire (BootOrder). Comanda doar afișează informații, fără să modifice ordinea de pornire. Dacă intrarea corectă funcționează, puteți schimba ordinea din setările UEFI ale calculatorului, mutând intrarea Linux Mint înaintea intrării Windows Boot Manager. Nu ștergeți intrări. Dacă intrarea lipsește, publicați rezultatul comenzii pe forum înainte de a încerca reinstalarea încărcătorului de pornire.

Eroare Secure Boot Violation
----------------------------

.. note::

   Capturile din acest articol sunt ilustrative, preluate din ghidul oficial. Aspectul și denumirile pot varia în funcție de versiune și limbă.

.. figure:: images/secureboot-violation.jpg
   :alt: Exemplu de mesaj Secure Boot Violation
   :align: center

   Mesajul poate diferi în funcție de producător.

Secure Boot verifică semnăturile componentelor de pornire. Dacă sistemul nu pornește, notați eroarea și verificați dacă apare înainte sau după instalare. Verificați mai întâi imaginea ISO și încercați un mediu de instalare actual, verificat. Un driver suplimentar poate necesita înregistrarea unei chei MOK (Machine Owner Key), folosită pentru autorizarea anumitor module suplimentare. Dacă luați în calcul dezactivarea Secure Boot în UEFI, verificați efectele asupra Windows și salvați cheia de recuperare BitLocker înainte de modificare. Nu dezactivați protecția ca pas implicit și nu reinstalați fără copii de rezervă.

Dacă meniul GRUB este ascuns, pe multe calculatoare poate fi afișat ținând apăsată tasta Shift în modul BIOS sau apăsând repetat Esc imediat după ecranul inițial afișat de UEFI. Din opțiunile avansate puteți alege un nucleu anterior sau modul de recuperare (Recovery mode), dacă este disponibil. Nu folosiți opțiuni de reparare pe care nu le înțelegeți.

Dacă sistemul pornește, dar o funcție nu funcționează corect
------------------------------------------------------------

Consultați ghidurile de :doc:`depanare a conexiunii Wi-Fi <wifi>` și de :doc:`depanare a sunetului <sunet>`, precum și ghidurile despre :doc:`drivere <drivere>` și :doc:`imprimante și scanere <imprimante>`. Testați o singură modificare odată, pentru a putea identifica ce a rezolvat problema.

Informații utile pentru diagnostic
----------------------------------

Deschideți terminalul și executați::

   inxi -Fz
   uname -r
   df -h
   journalctl -b -p warning --no-pager

Prima comandă oferă un rezumat al componentelor hardware și al sistemului; opțiunea ``-z`` filtrează anumite informații sensibile, dar nu înlocuiește verificarea manuală. A doua comandă afișează versiunea nucleului, iar a treia spațiul disponibil pe sistemele de fișiere montate. Ultima afișează avertismentele și erorile înregistrate de la ultima pornire; nu toate indică probleme care trebuie remediate. Nu publicați parole, tokenuri, chei, date personale, adrese publice sau jurnale integrale fără verificare.

Cum formulați întrebarea pe forum
---------------------------------

Accesați `forumul Linux Mint România <https://forums.linux-mint.ro/>`_. Căutați dacă există deja o soluție și, dacă nu, deschideți un subiect cu titlu clar, de exemplu „Adaptorul Wi-Fi nu apare după actualizare”. Includeți:

* versiunea și ediția Linux Mint;
* modelul componentei afectate;
* ce încercați să faceți și ce se întâmplă în loc;
* când a început problema și ce ați schimbat înainte;
* rezultatele testelor și mesajele exacte de eroare, fără informații sensibile.

Păstrați discuția într-un singur subiect. Dacă ați găsit rezolvarea, publicați și pașii care au funcționat, pentru ca următorul utilizator să poată beneficia de ei.
