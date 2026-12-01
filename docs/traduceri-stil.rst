Reguli și stil de traducere
===========================

O traducere bună îi permite utilizatorului să înțeleagă interfața fără să fie
nevoit să consulte textul original în engleză. Acest ghid stabilește convențiile
editoriale propuse de comunitatea Linux Mint România pentru contribuțiile la
traducerea aplicațiilor Linux Mint.

.. note::

   Aceste convenții privesc textele interfeței software, nu stilul de adresare
   din ghidurile de utilizare ale acestui site. Pentru proiectele externe,
   respectați și regulile echipei responsabile de traducerea respectivă.

Sensul și contextul
-------------------

Traduceți sensul mesajului, nu fiecare cuvânt separat. Înainte de a alege o
formulare, identificați locul în care apare textul, acțiunea descrisă și
persoana căreia îi este destinat. Același cuvânt englezesc poate avea sensuri
diferite într-un meniu, într-o setare sau într-un mesaj de eroare.

Folosiți expresii naturale în română. Evitați traducerile literale, formulările
forțate și termenii englezești inutili. Denumirile proprii, comenzile și
etichetele care apar efectiv în engleză trebuie însă păstrate atunci când sunt
necesare pentru identificarea unui element.

Adresarea utilizatorului
------------------------

În interfețele traduse conform convențiilor comunității, folosiți persoana a II-a
singular atunci când mesajul se adresează direct utilizatorului. Pentru acțiuni,
imperativul este adesea cea mai clară alegere: „Introdu”, „Salvează”, „Alege”.
Evitați alternarea între singular, plural și formule de politețe în aceeași
interfață.

Preferăm formulările care nu presupun genul utilizatorului. Mesajele de stare
pot fi formulate impersonal sau prin descrierea rezultatului. În cazul unei
confirmări, o formulare la persoana I plural este acceptabilă dacă se potrivește
stilului aplicației, dar nu este obligatorie.

.. list-table:: Exemple de formulări
   :header-rows: 1
   :widths: 34 33 33

   * - Text original
     - De evitat
     - Preferat
   * - Are you sure you want to delete this item?
     - Sigur doriți să ștergeți acest element?
     - Sigur dorești să ștergi acest element?
   * - You must be logged in to continue
     - Trebuie să fii autentificat pentru a continua.
     - Autentifică-te pentru a continua.
   * - Enter your username and password
     - Introduceți numele de utilizator și parola.
     - Introdu numele de utilizator și parola.
   * - Login successful
     - Ești autentificat.
     - Autentificare reușită.

Claritate și consecvență
------------------------

Un termen trebuie tradus consecvent atunci când are același sens. Consultați
traducerile existente ale aplicației și, pentru termeni de utilizare generală,
:doc:`glosarul <glosar>`. Nu introduceți sinonime doar pentru a varia exprimarea.
Dacă o traducere stabilită este neclară, discutați schimbarea înainte de a o
aplica în mai multe locuri.

Butoanele și mesajele de stare trebuie să fie concise. În cazul erorilor,
păstrați informația care ajută utilizatorul să înțeleagă cauza sau să remedieze
problema. De exemplu, „Nu ai permisiunea să accesezi această pagină” este mai
explicit decât „Acces interzis” când spațiul permite acest lucru.

Folosiți diacriticele românești corecte (ă, â, î, ș, ț), inclusiv în majuscule.
Respectați punctuația și evitați abrevierile greu de înțeles.

Elemente tehnice
----------------

Textele pot conține variabile, marcaje de formatare și caractere cu semnificație
specială. Păstrați identificatorii și tipurile variabilelor. Nu schimbați ordinea
argumentelor decât dacă formatul permite explicit acest lucru și noua ordine
este corectă. Respectați comentariile oferite de dezvoltatori.

De exemplu, ``%(name)s`` trebuie să rămână ``%(name)s``, nu ``%(nume)s``.
Detalii și exemple suplimentare sunt disponibile în :doc:`traduceri-verificare`.

Înainte de trimitere
--------------------

Citiți traducerea ca pe un text românesc independent, apoi comparați-o cu
originalul. Verificați dacă păstrează sensul, este clară, folosește termenii
consecvenți și respectă structura tehnică. Dacă există dubii, discutați-le pe
`forumul comunității <https://forums.linux-mint.ro/>`_ în loc să ghiciți sensul.

Pentru fluxul de lucru, consultați :doc:`traduceri-launchpad`.

Proveniență
-----------

Ghid adaptat din articolul comunității „Ghid de traducere Linux Mint – reguli și
stil”, publicat pe forum la 15 ianuarie 2026. Exemplele au fost revizuite pentru
consecvență și neutralitate de gen.
