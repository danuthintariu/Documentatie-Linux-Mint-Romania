Crearea stickului USB de instalare
==================================

Imaginea ISO verificată trebuie scrisă pe un stick USB astfel încât calculatorul să poată porni de pe el. Copierea obișnuită a fișierului ISO pe stick nu este suficientă.

Folosiți un stick de cel puțin 8 GB, cu suficient spațiu pentru imaginea ISO aleasă. Salvați în altă parte toate fișierele de pe stick. Deconectați celelalte unități externe pentru a evita alegerea uneia greșite.

.. warning::

   Scrierea imaginii va suprascrie conținutul stickului selectat. Verificați modelul și capacitatea înainte de confirmare.

Dacă folosiți Linux Mint
------------------------

1. Introduceți stickul USB.
2. Faceți clic dreapta pe imaginea ISO în managerul de fișiere și alegeți opțiunea de scriere a imaginii pe un stick USB de pornire (bootabil), sau căutați instrumentul de scriere a imaginilor USB (USB Image Writer) în meniu.
3. Selectați imaginea ISO în primul câmp și stickul în al doilea. Verificați încă o dată capacitatea dispozitivului.
4. Apăsați **Scrie** (Write), introduceți parola dacă este solicitată și așteptați mesajul de finalizare.

.. note::

   Capturile din acest articol sunt ilustrative, preluate din ghidul oficial. Aspectul și denumirile pot varia în funcție de versiune și limbă.

.. figure:: images/mintstick.png
   :alt: Imaginea ISO și dispozitivul USB selectate în USB Image Writer
   :align: center

   Imaginea ISO și dispozitivul USB selectate în USB Image Writer.

Dacă folosiți Windows sau macOS
-------------------------------

Descărcați `balenaEtcher <https://etcher.balena.io/>`_ și instalați versiunea potrivită sistemului. Deschideți aplicația, selectați fișierul ISO prin **Flash from file** (în versiunile mai vechi, Select image), apoi alegeți stickul prin **Select target**. Apăsați **Flash** și așteptați finalizarea scrierii și a verificării automate.

.. figure:: images/etcher.png
   :alt: Interfața balenaEtcher pentru alegerea imaginii și a destinației
   :align: center

   Interfața balenaEtcher pentru alegerea imaginii și a destinației.

Dacă Windows oferă ulterior formatarea stickului pentru că nu recunoaște partițiile Linux, refuzați. În caz contrar veți distruge mediul de instalare.

Porniți calculatorul de pe stick
--------------------------------

Lăsați stickul conectat și reporniți calculatorul. Apăsați tasta meniului temporar de pornire imediat după pornire: este adesea F12, F11, Esc sau F9, dar depinde de model. Nu modificați setările firmware-ului dacă puteți folosi acest meniu.

Selectați intrarea USB. Pentru un calculator pe care păstrați Windows instalat în UEFI, selectați intrarea UEFI a stickului. În meniul Linux Mint alegeți opțiunea Pornește Linux Mint (Start Linux Mint).

.. figure:: images/grub-efi.png
   :alt: Exemplu de meniu GRUB pe un calculator cu UEFI
   :align: center

   Exemplu de meniu GRUB pe un calculator cu UEFI.

Pe calculatoare mai vechi este posibil să vedeți un ecran diferit, inclusiv o numărătoare inversă care pornește automat sistemul.

.. figure:: images/isolinux.png
   :alt: Exemplu de ecran de pornire în modul BIOS tradițional
   :align: center

   Exemplu de ecran de pornire în modul BIOS tradițional.

Dacă stickul nu pornește
------------------------

* Dacă stickul USB nu apare în meniul de pornire, încercați un alt port, reporniți și verificați dacă stickul a fost scris complet.
* Dacă apare o eroare la citirea imaginii, verificați din nou imaginea ISO și rescrieți stickul.
* Dacă apare un ecran negru după selectarea Linux Mint, încercați opțiunea Mod de compatibilitate (Compatibility mode), dacă este disponibilă. Aceasta poate reduce temporar accelerarea grafică pentru a permite pornirea.
* Dacă vedeți o eroare Secure Boot, notați mesajul exact; nu dezactivați această protecție fără să înțelegeți efectele, mai ales când păstrați Windows cu BitLocker.

Pornirea cu opțiuni grafice de compatibilitate
----------------------------------------------

Dacă ecranul rămâne negru, încercați mai întâi **Mod de compatibilitate** (Compatibility mode) din meniul stickului. Dacă nici acesta nu funcționează, pentru unele plăci video poate fi util parametrul temporar ``nomodeset``. Acesta împiedică inițializarea normală a modurilor video în timpul pornirii și poate reduce rezoluția sau performanța grafică.

* În meniul GRUB (UEFI), selectați Start Linux Mint și apăsați E. Găsiți pe linia cu parametrii de pornire ai nucleului textul ``quiet splash``, înlocuiți-l cu ``nomodeset`` și porniți cu F10.
* În meniul ISOLINUX (BIOS), selectați Start Linux Mint, apăsați Tab și înlocuiți ``quiet splash`` cu ``nomodeset``, apoi apăsați Enter.

.. figure:: images/efi-nomodeset.png
   :alt: Exemplu de editare temporară a parametrilor de pornire UEFI
   :align: center

   Modificarea temporară a opțiunilor din meniul GRUB.

.. figure:: images/isolinux-nomodeset.png
   :alt: Exemplu de editare a opțiunilor de pornire în BIOS
   :align: center

   Modificarea temporară a opțiunilor din meniul ISOLINUX.

Aceste modificări nu sunt permanente. Dacă opțiunea permite pornirea, verificați driverele după instalare (:doc:`drivere`). Nu adăugați parametri permanenți înainte de a înțelege cauza.

Dacă nu puteți folosi USB
-------------------------

Un calculator care permite pornirea de pe o unitate optică poate porni și de pe un DVD, dacă imaginea încape pe el. Folosiți un program de inscripționare (de exemplu funcția Burn disc image din Windows sau Xfburn în Linux) și alegeți scrierea unei imagini de disc, nu copierea fișierului ISO pe DVD. Activați verificarea după scriere, dacă este disponibilă. După scriere ar trebui să vedeți fișierele și directoarele imaginii pe disc, nu doar fișierul ISO. Pornirea de pe DVD este mai lentă.

Când apare desktopul Linux Mint, continuați cu articolul „:doc:`instalare`”.
