Descărcarea imaginii ISO
========================

Imaginea ISO este un fișier care conține sistemul de operare Linux Mint și programul de instalare. Acest fișier nu se instalează ca o aplicație Windows și nu trebuie dezarhivat pentru a crea un stick USB de instalare.

Alegerea versiunii și a ediției
-------------------------------

Accesați `pagina de descărcare Linux Mint <https://linux-mint.ro/download/>`_.

Alegeți o versiune stabilă, care beneficiază în continuare de actualizări de securitate, și ediția potrivită nevoilor dumneavoastră, conform recomandărilor din :doc:`ghidul de alegere a ediției <alegere>`.

Dacă nu doriți să testați o versiune aflată în dezvoltare, evitați imaginile marcate BETA. Acestea sunt destinate în principal testării și pot conține erori.

Din lista serverelor de descărcare (mirrors), alegeți un server apropiat de locația dumneavoastră. Descărcarea directă prin HTTPS este cea mai simplă metodă pentru începători.

Dacă preferați descărcarea prin BitTorrent, utilizați fișierul torrent disponibil pe pagina oficială Linux Mint.

Pentru Linux Mint Debian Edition (LMDE), utilizați pagina oficială de descărcare indicată în :doc:`ghidul dedicat LMDE <lmde>`. Directorul ``stable`` de pe serverele de descărcare conține imaginile ISO ale edițiilor Linux Mint bazate pe Ubuntu, nu imaginile LMDE.

Identificarea imaginii ISO
--------------------------

Numele imaginii ISO conține informații despre versiunea, ediția și arhitectura sistemului de operare.

De exemplu:

.. code-block:: text

   linuxmint-27-cinnamon-64bit.iso

Componentele acestui nume au următoarele semnificații:

* ``linuxmint`` — numele distribuției Linux.
* ``27`` — versiunea sistemului de operare.
* ``cinnamon`` — ediția Linux Mint, care utilizează mediul desktop Cinnamon.
* ``64bit`` — arhitectura pe 64 de biți.
* ``.iso`` — extensia fișierului imagine.

Numele fișierului este un exemplu și diferă în funcție de versiunea și ediția descărcată. Folosiți întotdeauna numele exact al fișierului dumneavoastră în comenzile de verificare.

Așteptați finalizarea descărcării înainte de a continua. Dacă browserul indică faptul că descărcarea este încă în curs, fișierul nu este pregătit pentru utilizare.

Descărcarea fișierelor de verificare
------------------------------------

Pe lângă imaginea ISO, este recomandat să descărcați și cele două fișiere necesare verificării integrității și autenticității acesteia.

Creați un director separat, de exemplu ``LinuxMint``, în directorul Descărcări, și salvați în acesta următoarele trei fișiere:

* Imaginea ISO — conține sistemul de operare și programul de instalare.
* ``sha256sum.txt`` — conține sumele de control SHA256, utilizate pentru verificarea integrității imaginii ISO.
* ``sha256sum.txt.gpg`` — conține semnătura digitală a fișierului cu sumele de control, utilizată pentru verificarea autenticității acestuia.

Fișierele de verificare se găsesc în directorul corespunzător versiunii Linux Mint, pe serverul de descărcare.

Dacă browserul afișează conținutul unui fișier în loc să îl descarce, reveniți la lista de fișiere, faceți clic dreapta pe legătura corespunzătoare și selectați opțiunea de salvare a legăturii (Save Link As).

Nu copiați manual conținutul fișierului într-un document nou. Verificarea semnăturii digitale necesită fișierul original, nemodificat.

Dacă pagina comunității vă oferă o legătură directă către imaginea ISO, fără celelalte două fișiere, accesați `serverul de descărcare Kernel.org <https://mirrors.edge.kernel.org/linuxmint/stable/>`_.

Selectați directorul corespunzător versiunii Linux Mint pe care ați descărcat-o și descărcați fișierele de verificare din acel director.

Pentru LMDE, utilizați serverele indicate pe pagina oficială de descărcare a acestei distribuții.

Lista completă a serverelor de descărcare pentru edițiile Linux Mint bazate pe Ubuntu este disponibilă pe `site-ul oficial Linux Mint <https://linuxmint.com/download.php>`_.

.. warning::

   Imaginea ISO și cele două fișiere de verificare trebuie să provină din aceeași versiune Linux Mint. Utilizarea fișierelor de verificare corespunzătoare unei alte versiuni poate conduce la rezultate incorecte.

Ce urmează?
-----------

După finalizarea descărcării, verificați integritatea și autenticitatea imaginii ISO înainte de a o utiliza pentru instalarea sistemului de operare.

Continuați cu :doc:`verificarea imaginii ISO <verificare>`, apoi cu :doc:`crearea stickului USB de instalare <usb>`.
