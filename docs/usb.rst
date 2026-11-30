Crearea și pornirea stickului USB
=================================

Imaginea ISO verificată trebuie scrisă pe un stick USB astfel încât calculatorul să poată porni de pe el. Copierea obișnuită a fișierului ISO pe stick nu este suficientă.

Folosiți un stick de cel puțin 8 GB, dacă imaginea aleasă încape pe acesta. Salvați în altă parte toate fișierele de pe stick. Deconectați celelalte unități externe pentru a evita alegerea uneia greșite.

.. warning::

   Scrierea imaginii va suprascrie conținutul stickului selectat. Verificați modelul și capacitatea înainte de confirmare.

Dacă folosiți Linux Mint
------------------------

1. Introduceți stickul USB.
2. Faceți clic dreapta pe imaginea ISO în managerul de fișiere și alegeți opțiunea de creare a unui stick bootabil, sau căutați **USB Image Writer** în meniu.
3. Selectați imaginea ISO în primul câmp și stickul în al doilea. Verificați încă o dată capacitatea dispozitivului.
4. Apăsați **Write** (Scrie), introduceți parola dacă este solicitată și așteptați mesajul de finalizare.

.. figure:: images/mintstick.png
   :alt: Imaginea ISO și dispozitivul USB selectate în USB Image Writer
   :align: center

   Imaginea ISO și dispozitivul USB selectate în USB Image Writer.

Dacă folosiți Windows sau macOS
-------------------------------

Descărcați `balenaEtcher <https://etcher.balena.io/>`_ și instalați versiunea potrivită sistemului. Deschideți aplicația, selectați fișierul ISO prin **Flash from file** (în versiunile mai vechi, Select image), apoi alegeți stickul prin **Select target**. Apăsați **Flash** și așteptați și etapa de verificare a scrierii.

.. figure:: images/etcher.png
   :alt: Interfața balenaEtcher pentru alegerea imaginii și a destinației
   :align: center

   Interfața balenaEtcher pentru alegerea imaginii și a destinației.

Dacă Windows oferă ulterior formatarea stickului pentru că nu recunoaște partițiile Linux, refuzați. În caz contrar veți distruge mediul de instalare.

Porniți calculatorul de pe stick
--------------------------------

Lăsați stickul conectat și reporniți calculatorul. Apăsați tasta meniului temporar de pornire imediat după pornire: este adesea F12, F11, Esc sau F9, dar depinde de model. Nu modificați setările firmware-ului dacă puteți folosi acest meniu.

Selectați intrarea USB. Pentru un calculator pe care păstrați Windows instalat în UEFI, selectați intrarea UEFI a stickului. În meniul Linux Mint alegeți opțiunea normală de pornire (Start Linux Mint).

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

* Dacă USB nu apare în meniu, încercați un alt port, reporniți și verificați dacă stickul a fost scris complet.
* Dacă apare o eroare la citirea imaginii, verificați ISO din nou și rescrieți stickul.
* Dacă apare un ecran negru după selectarea Linux Mint, încercați opțiunea Compatibility mode, dacă este disponibilă. Aceasta poate reduce temporar accelerarea grafică pentru a permite pornirea.
* Dacă vedeți o eroare Secure Boot, notați mesajul exact; nu dezactivați această protecție fără să înțelegeți efectele, mai ales când păstrați Windows cu BitLocker.

Când apare desktopul Linux Mint, continuați cu :doc:`instalare`.
