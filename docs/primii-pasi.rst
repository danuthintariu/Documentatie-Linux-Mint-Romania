Primii pași după instalare
==========================

După prima autentificare, efectuați câteva verificări înainte de a personaliza sistemul. Scopul este să obțineți o instalare funcțională, actualizată și ușor de recuperat.

Conexiunea și limba
-------------------

Pentru Wi-Fi apăsați pictograma rețelei din panou, selectați rețeaua proprie și introduceți parola. Verificați accesul deschizând o pagină în browser. Dacă rețeaua nu apare, consultați :doc:`wifi`.

Deschideți setările de limbă căutând Languages (Limbi) în meniu. Dacă sunt oferite pachete de traducere lipsă, instalați-le și selectați româna drept limbă preferată. Este posibil să fie necesară deconectarea și reconectarea la sesiune. Verificați separat aranjamentul tastaturii și fusul orar.

.. figure:: images/mintlocale.png
   :alt: Instrumentul de configurare a limbii
   :align: center

   Instrumentul de configurare a limbii.

Configurați recuperarea și instalați actualizările
--------------------------------------------------

Deschideți Timeshift și configurați primul instantaneu conform :doc:`timeshift`. Apoi deschideți Managerul de actualizări și aplicați actualizările disponibile conform :doc:`actualizari`. Reporniți dacă este necesar. Configurați și copia de rezervă separată pentru date conform :doc:`backup`.

Verificați hardware-ul
----------------------

Deschideți Managerul de drivere, conform :doc:`drivere`, și instalați un driver suplimentar numai dacă este necesar. Testați sunetul, afișajul, suspendarea și reluarea activității, tastatura și dispozitivele USB. Conectați imprimanta și verificați o pagină de test conform :doc:`imprimante`.

Instalați codecurile multimedia
-------------------------------

Dacă nu le-ați instalat în timpul instalării sistemului, căutați Install Multimedia Codecs în meniu, dacă opțiunea există, sau căutați pachetul ``mint-meta-codecs`` în Managerul de aplicații. Pe edițiile standard bazate pe Ubuntu puteți folosi și terminalul::

   sudo apt update
   sudo apt install mint-meta-codecs

Citiți lista pachetelor înainte de confirmare. Testați apoi un fișier audio și unul video. Dacă pachetul nu există în depozitele sistemului, nu descărcați variante de pe site-uri necunoscute.

Personalizați și instalați aplicații
------------------------------------

Modificați fundalul, tema și dimensiunile panoului din setările desktopului. Începeți cu opțiunile integrate și instalați aplicațiile necesare conform :doc:`aplicatii`. Evitați scripturile de optimizare care schimbă multe setări simultan. Importați documentele numai după ce ați verificat că noul sistem funcționează stabil.
