Drivere și hardware
===================

Un driver este o componentă software care permite sistemului de operare să comunice cu un dispozitiv. În Linux Mint, multe drivere sunt incluse în nucleul Linux și funcționează fără instalare separată. Administratorul de drivere oferă variante suplimentare pentru anumite plăci video și adaptoare de rețea. Nu este necesar să instalați drivere pentru fiecare componentă.

.. note::

   Instrucțiunile pentru Administratorul de drivere se referă la edițiile bazate pe Ubuntu. Pentru LMDE, consultați :doc:`lmde`.

Verificarea driverelor disponibile
----------------------------------

Conectați calculatorul la internet. Căutați **Administrator drivere** (Driver Manager) în meniul aplicațiilor și introduceți parola când este solicitată. Așteptați până când sunt identificate dispozitivele.

.. note::

   Capturile din acest articol sunt ilustrative, preluate din ghidul oficial. Aspectul și denumirile pot varia în funcție de versiune și limbă.

.. figure:: images/mintdrivers.png
   :alt: Administratorul de drivere afișând variante pentru o placă video NVIDIA
   :align: center

   Administratorul de drivere afișând variante pentru o placă video NVIDIA.

Dacă apar mai multe drivere pentru același dispozitiv, începeți cu varianta marcată ca recomandată, dacă este disponibilă pentru dispozitivul dumneavoastră. Selectați-o, apăsați Aplică modificările (Apply Changes) și așteptați terminarea. Nu instalați o anumită versiune de driver doar pentru că apare în captură; versiunea potrivită depinde de modelul plăcii video. Reporniți când este necesar și verificați dispozitivul.

Dacă nu apare niciun driver suplimentar și dispozitivele funcționează, nu trebuie să faceți nimic. Dacă Administratorul de drivere nu se poate conecta la internet, încercați un cablu Ethernet sau partajarea conexiunii unui telefon prin USB. În anumite cazuri poate solicita stickul de instalare.

.. figure:: images/mintdrivers-2.png
   :alt: Mesaj de lipsă a conexiunii la internet în Administratorul de drivere
   :align: center

   Mesaj de lipsă a conexiunii la internet în Administratorul de drivere.

Instalarea fără internet
------------------------

Dacă Administratorul de drivere cere o sursă locală de pachete, introduceți stickul folosit la instalare. Așteptați să apară în managerul de fișiere și confirmați în Administratorul de drivere. Unele drivere pot fi deja incluse în mediul de instalare. Nu toate driverele există pe stick; în acest caz folosiți o conexiune prin cablu sau partajarea prin USB a internetului de pe telefon.

Pentru o placă NVIDIA, evitați fișierele de instalare ``.run`` descărcate la întâmplare. Folosiți Administratorul de drivere, iar dacă ecranul nu pornește, consultați :doc:`opțiunile de pornire în modul de compatibilitate <usb>`.

Identificarea unui dispozitiv problematic
-----------------------------------------

Deschideți terminalul și executați comanda relevantă::

   inxi -G
   inxi -N
   lspci -nn
   lsusb

Prima afișează informații despre dispozitivele grafice, a doua despre adaptoarele de rețea, iar ultimele două afișează dispozitivele PCI și USB. Pentru a vedea driverele utilizate de dispozitivele PCI puteți folosi ``lspci -nnk``. Notați modelul și identificatorul dispozitivului, nu doar marca.

Dacă un driver nou provoacă probleme
------------------------------------

Dacă sistemul pornește, reveniți în Administratorul de drivere, selectați varianta funcțională disponibilă și aplicați modificările. Dacă apare un ecran negru, încercați un nucleu anterior prin meniul GRUB, dacă problema a început după o actualizare a nucleului. Puteți reveni și la un instantaneu creat cu :doc:`Timeshift <timeshift>` înainte de modificare.

Secure Boot poate solicita înregistrarea unei chei pentru module suplimentare. Urmați indicațiile generate pentru instalarea respectivă; nu dezactivați protecțiile din setările UEFI la întâmplare. Dacă nu puteți porni sistemul, urmați articolul „:doc:`depanare`”.
