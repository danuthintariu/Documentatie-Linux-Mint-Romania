Fișiere, discuri și permisiuni
==============================

Managerul de fișiere este aplicația pentru organizarea documentelor și accesarea dispozitivelor de stocare. Se numește Nemo în Cinnamon, Caja în MATE și Thunar în Xfce.

Organizarea fișierelor
----------------------

Deschideți directorul personal (Home) din managerul de fișiere. Aici se află directoarele pentru documente, imagini, descărcări și alte date ale contului. Creați un director nou din meniul contextual și folosiți Ctrl+C și Ctrl+V pentru copiere, respectiv Ctrl+X și Ctrl+V pentru mutare. În general, fișierele șterse de pe discul local ajung în Coș, dacă dispozitivul permite această funcție. Nu presupuneți că puteți recupera din Coș orice fișier șters de pe un disc extern.

Ctrl+H afișează fișierele ascunse. Multe încep cu punct și păstrează setările aplicațiilor. Nu le ștergeți doar pentru a elibera spațiu.

Discuri și stickuri USB
-----------------------

Conectați dispozitivul și selectați-l în bara laterală. Sistemul îl montează, adică îl face accesibil printr-un director. După copierea fișierelor, așteptați finalizarea transferului și folosiți pictograma de demontare sau scoatere în siguranță înainte de deconectare.

Pentru informații despre spațiu și partiții folosiți::

   df -h
   lsblk -f

Prima comandă arată spațiul utilizat și disponibil pe sistemele de fișiere montate, a doua identifică sistemele de fișiere și punctele de montare. Nu formatați o unitate dacă nu recunoașteți conținutul sau dacă doriți să recuperați date de pe ea.

Cum sunt organizate directoarele Linux
--------------------------------------

Spre deosebire de Windows, unde unitățile sunt adesea C: și D:, Linux prezintă un singur arbore de directoare pornind de la ``/``. De exemplu:

* ``/home/alex`` este directorul personal al utilizatorului alex (numele este un exemplu).
* ``/etc`` conține multe dintre configurările sistemului.
* ``/media/alex`` poate conține punctele de montare ale dispozitivelor externe accesate de alex.

Pentru uz zilnic lucrați în directorul personal. Nu ștergeți fișiere din directoarele de sistem pentru a elibera spațiu. Linux face diferența între litere mari și mici pe sistemele de fișiere precum ext4: ``Raport.txt`` și ``raport.txt`` pot fi fișiere distincte.

Permisiuni
----------

Pe sistemele de fișiere Linux, fiecare fișier are un proprietar și permisiuni de citire, scriere și executare. În managerul de fișiere deschideți Proprietăți → Permisiuni pentru a le consulta. În terminal, ``ls -l`` afișează permisiunile din directorul curent. De exemplu, ``-rw-r--r--`` înseamnă că proprietarul poate citi și scrie, iar grupul și ceilalți pot citi.

Pentru un script propriu, ``chmod u+x script.sh`` acordă proprietarului permisiunea de executare a fișierului; nu faceți executabil un script necunoscut. Nu folosiți recursiv comanda ``chmod 777`` și nu schimbați proprietarul directoarelor de sistem. Pentru fișiere de pe NTFS sau exFAT, permisiunile depind și de modul de montare.

Dacă nu puteți deschide un fișier, verificați mai întâi dacă discul este montat și dacă aveți permisiunea de citire. Dacă nu puteți salva modificările, verificați spațiul disponibil, permisiunea de scriere și dacă discul a fost montat doar pentru citire. Pentru date importante, consultați articolul „:doc:`backup`”.
