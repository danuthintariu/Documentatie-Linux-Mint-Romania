Drivere și hardware
===================

În Linux Mint, multe drivere sunt incluse în nucleul Linux și funcționează fără instalare separată. Managerul de drivere oferă variante suplimentare pentru anumite plăci video și adaptoare de rețea. Nu este necesar să instalați drivere pentru fiecare componentă.

Verificarea driverelor disponibile
----------------------------------

Conectați calculatorul la internet. Căutați **Driver Manager** (Manager de drivere) în meniul aplicațiilor și introduceți parola când este solicitată. Așteptați să fie identificat hardware-ul.

.. figure:: images/mintdrivers.png
   :alt: Managerul de drivere afișând variante pentru o placă video NVIDIA
   :align: center

   Managerul de drivere afișând variante pentru o placă video NVIDIA.

Dacă apar mai multe drivere pentru același dispozitiv, începeți cu varianta marcată ca recomandată, dacă este potrivită pentru hardware. Selectați-o, apăsați Apply Changes (Aplică modificările) și așteptați terminarea. Nu folosiți numărul versiunii din captură ca recomandare pentru placa dumneavoastră. Reporniți când este necesar și verificați dispozitivul.

Dacă nu apare niciun driver suplimentar și dispozitivele funcționează, nu trebuie să faceți nimic. Dacă managerul nu se poate conecta la internet, încercați un cablu Ethernet sau partajarea conexiunii unui telefon prin USB. În anumite cazuri poate solicita stickul de instalare.

.. figure:: images/mintdrivers-2.png
   :alt: Mesaj de lipsă a conexiunii la internet în Managerul de drivere
   :align: center

   Mesaj de lipsă a conexiunii la internet în Managerul de drivere.

Instalarea fără internet
------------------------

Dacă Managerul de drivere cere o sursă offline, introduceți stickul folosit la instalare. Așteptați să apară în managerul de fișiere și confirmați în Managerul de drivere. Pot fi disponibile unele drivere incluse în mediul de instalare. Nu toate driverele există pe stick; în acest caz folosiți o conexiune prin cablu sau partajarea prin USB a internetului de pe telefon.

Pentru o placă NVIDIA, evitați instalatoarele .run descărcate la întâmplare. Folosiți Managerul de drivere, iar dacă ecranul nu pornește, consultați opțiunile temporare din :doc:`usb`.

Identificarea unui dispozitiv problematic
-----------------------------------------

Deschideți terminalul și executați comanda relevantă::

   inxi -G
   inxi -N
   lspci -nn
   lsusb

Prima descrie dispozitivele grafice, a doua rețeaua, iar ultimele două afișează dispozitivele PCI și USB. Pentru driverele PCI în utilizare puteți folosi ``lspci -nnk``. Notați modelul și identificatorul dispozitivului, nu doar marca.

Dacă un driver nou provoacă probleme
------------------------------------

Dacă sistemul pornește, reveniți în Managerul de drivere, selectați varianta funcțională disponibilă și aplicați modificările. Dacă apare un ecran negru, încercați un nucleu anterior prin meniul GRUB, dacă problema a început după o actualizare a nucleului. Puteți reveni și la un instantaneu :doc:`timeshift` creat înainte de modificare.

Secure Boot poate solicita înregistrarea unei chei pentru module suplimentare. Urmați indicațiile generate pentru instalarea respectivă; nu dezactivați protecțiile firmware-ului la întâmplare. Dacă nu puteți porni sistemul, urmați :doc:`depanare`.
