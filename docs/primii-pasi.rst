Primii pași după instalare
==========================

După prima autentificare, efectuați câteva verificări înainte de a personaliza sistemul. Scopul este să obțineți o instalare funcțională, actualizată și care poate fi restaurat în caz de probleme.

Conexiunea și limba
-------------------

Pentru Wi-Fi apăsați pictograma rețelei din panou, selectați rețeaua proprie și introduceți parola. Verificați conexiunea la internet deschizând o pagină web în browser. Dacă rețeaua nu apare, consultați articolul „:doc:`wifi`”.

Deschideți setările de limbă căutând Limbi (Languages) în meniu. Dacă instrumentul semnalează traduceri lipsă, instalați pachetele respective și selectați româna drept limbă preferată. Este posibil să fie necesară închiderea sesiunii și autentificarea din nou. Verificați separat dispunerea tastelor și fusul orar.

.. note::

   Capturile din acest articol sunt ilustrative, preluate din ghidul oficial. Aspectul și denumirile pot varia în funcție de versiune și limbă.

.. figure:: images/mintlocale.png
   :alt: Instrumentul de configurare a limbii
   :align: center

   Instrumentul de configurare a limbii.

În setările de limbă, verificați lista limbilor instalate și instalați pachetele lipsă pentru limba română dacă sunt semnalate. Selectați separat limba interfeței și regiunea pentru formatele de dată și numere, dacă instrumentul le oferă separat.

.. figure:: images/mintlocale-2.png
   :alt: Exemplu de instalare a suportului pentru limbă
   :align: center

   Verificarea pachetelor de limbă disponibile.

Configurați restaurarea sistemului și instalați actualizările
-------------------------------------------------------------

Deschideți Timeshift și creați primul instantaneu (copie a stării sistemului) conform :doc:`ghidului Timeshift <timeshift>`. Apoi deschideți Administratorul de actualizări și aplicați actualizările disponibile conform :doc:`ghidului de actualizare a sistemului <actualizari>`. Reporniți dacă este necesar. Configurați separat copiile de rezervă ale datelor personale conform :doc:`ghidului pentru copii de rezervă <backup>`.

Verificați componentele hardware
--------------------------------

Deschideți Administratorul de drivere, conform :doc:`ghidului pentru drivere <drivere>`, și instalați un driver suplimentar numai dacă este necesar. Testați sunetul, afișajul, intrarea în repaus și revenirea din repaus, tastatura și dispozitivele USB. Conectați imprimanta și imprimați o pagină de test conform :doc:`ghidului pentru imprimante și scanere <imprimante>`.

Instalați codecurile multimedia
-------------------------------

Dacă ați omis codecurile la instalarea sistemului, căutați opțiunea de instalare a codecurilor multimedia (Install Multimedia Codecs) în meniu, dacă opțiunea există, sau căutați pachetul ``mint-meta-codecs`` în Managerul de aplicații. Pe edițiile standard bazate pe Ubuntu puteți folosi și terminalul::

   sudo apt update
   sudo apt install mint-meta-codecs

Citiți lista pachetelor înainte de confirmare. Testați apoi un fișier audio și unul video. Dacă pachetul nu există în depozitele sistemului, nu descărcați variante de pe site-uri necunoscute.

.. figure:: images/mint-meta-codecs.png
   :alt: Exemplu de instalare a codecurilor multimedia
   :align: center

   Instalarea componentelor multimedia din Linux Mint.

Familiarizarea cu desktopul
---------------------------

În ediția Cinnamon, meniul de aplicații se află de obicei în colțul din stânga jos, iar ceasul, rețeaua și sunetul în zona de notificări. Managerul de fișiere deschide directorul personal. Din meniul de aplicații puteți căuta o aplicație după nume, inclusiv Terminal sau Setările sistemului. Terminalul este o fereastră în care introduceți comenzi sub formă de text. Deschideți-l din meniu, introduceți o comandă și apăsați Enter. În exemplele noastre copiați numai comanda, nu eventualul mesaj afișat după aceasta. Comenzile care încep cu ``sudo`` solicită de regulă parola contului cu drepturi de administrator. Când o introduceți, nu veți vedea caractere sau asteriscuri; este normal. Citiți întotdeauna explicația înainte de a executa o comandă. În MATE și Xfce, amplasarea poate fi diferită. Pentru a vă obișnui, deschideți un document, creați un director de test și încercați căutarea unei aplicații înainte de a modifica interfața.

Personalizați și instalați aplicații
------------------------------------

Modificați fundalul, tema și dimensiunile panoului din setările desktopului. Începeți cu opțiunile integrate și instalați aplicațiile necesare conform :doc:`ghidului de instalare a aplicațiilor <aplicatii>`. Evitați scripturile de optimizare care schimbă multe setări simultan. Importați documentele numai după ce ați verificat că noul sistem funcționează stabil.
