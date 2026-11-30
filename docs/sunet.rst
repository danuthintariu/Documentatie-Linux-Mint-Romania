Depanarea sunetului
===================

Dacă nu se aude nimic sau microfonul nu funcționează, începeți cu setările desktopului. Nu reinstalați sistemul sau driverele înainte de a verifica ieșirea audio.

Verificați redarea
------------------

Apăsați pictograma difuzorului din panou și verificați nivelul volumului. Deschideți setările de sunet și căutați fila Output (Ieșire). Selectați difuzoarele interne, căștile sau ieșirea HDMI dorită. Un monitor conectat prin HDMI poate deveni ieșirea implicită chiar dacă nu are difuzoare.

Redați un fișier audio local și urmăriți dacă indicatorul de nivel reacționează. Verificați dacă aplicația are propriul volum dezactivat. Testați și cu altă aplicație; dacă doar una nu funcționează, problema poate fi în configurarea acesteia.

Microfonul
----------

În fila Input (Intrare) selectați microfonul dorit, vorbiți și observați indicatorul de nivel. Verificați comutatorul fizic al microfonului și permisiunile aplicației. Pentru un headset Bluetooth, profilul folosit pentru conversații poate avea altă calitate decât profilul de redare muzicală.

Identificați dispozitivele
--------------------------

În terminal executați::

   inxi -A
   aplay -l
   arecord -l

Aceste comenzi afișează informații despre dispozitivele audio și interfețele de redare sau înregistrare. Pentru serverul audio puteți încerca ``pactl info``, iar pe sisteme PipeWire ``wpctl status`` dacă utilitarul este disponibil. Nu aplicați comenzi de resetare pentru un server audio pe care sistemul nu îl folosește.

Dacă problema a apărut după actualizare
---------------------------------------

Notați versiunea nucleului cu ``uname -r``. Dacă există un nucleu anterior funcțional, testați-l conform :doc:`actualizari`. Dacă dispozitivul a încetat să fie detectat după o modificare importantă, puteți utiliza :doc:`timeshift` pentru revenire. Pentru ajutor includeți rezultatele comenzilor și tipul ieșirii (internă, USB, HDMI sau Bluetooth), conform :doc:`depanare`.
