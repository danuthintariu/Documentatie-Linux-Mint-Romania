Depanarea sunetului
===================

Dacă nu se aude nimic sau microfonul nu funcționează, începeți cu setările desktopului. Nu reinstalați sistemul sau driverele înainte de a verifica ieșirea audio.

Verificați redarea sunetului
----------------------------

Apăsați pictograma difuzorului din panou și verificați nivelul volumului. Deschideți setările de sunet și căutați fila Ieșire (Output). Selectați difuzoarele interne, căștile sau ieșirea HDMI dorită. Un monitor conectat prin HDMI poate deveni ieșirea implicită chiar dacă nu are difuzoare.

Redați un fișier audio local și urmăriți dacă indicatorul de nivel reacționează. Verificați dacă sunetul este dezactivat în aplicația respectivă sau dacă volumul acesteia este prea mic. Testați și cu altă aplicație; dacă problema apare doar într-o aplicație, problema poate fi în configurarea acesteia.

Microfonul
----------

În fila Intrare (Input) selectați microfonul dorit, vorbiți și observați indicatorul de nivel. Verificați comutatorul fizic al microfonului și permisiunile aplicației. Pentru căști Bluetooth, profilul folosit pentru conversații poate oferi o calitate mai redusă a sunetului decât profilul de redare muzicală.

Căști Bluetooth și sunet HDMI
-----------------------------

Pentru căști Bluetooth, deschideți managerul Bluetooth, porniți căștile în modul de asociere, selectați dispozitivul și confirmați conectarea. În setările de sunet, selectați căștile drept ieșire. Profilul de redare stereo oferă în general o calitate mai bună decât profilul de conversație, dar poate să nu permită folosirea microfonului. Dacă Bluetooth nu apare, verificați modul avion și rezultatul comenzii ``rfkill list``. Pentru HDMI, alegeți ieșirea corespunzătoare monitorului sau televizorului și verificați volumul și pe acesta.

Identificați dispozitivele
--------------------------

În terminal executați::

   inxi -A
   aplay -l
   arecord -l

Aceste comenzi afișează informații despre dispozitivele audio și interfețele de redare sau înregistrare. Pentru a identifica sistemul care gestionează sunetul, puteți folosi ``pactl info``, iar pe sisteme PipeWire ``wpctl status`` dacă utilitarul respectiv este disponibil. Nu aplicați comenzi de resetare pentru un server audio pe care sistemul nu îl folosește.

Dacă problema a apărut după actualizare
---------------------------------------

Notați versiunea nucleului cu ``uname -r``. Dacă există un nucleu anterior funcțional, testați-l conform :doc:`ghidului de actualizare a sistemului <actualizari>`. Dacă dispozitivul a încetat să fie detectat după o modificare importantă, puteți folosi :doc:`Timeshift <timeshift>` pentru a restaura o stare anterioară a sistemului. Pentru ajutor includeți rezultatele comenzilor și tipul ieșirii (internă, USB, HDMI sau Bluetooth), conform :doc:`ghidului de depanare <depanare>`.
