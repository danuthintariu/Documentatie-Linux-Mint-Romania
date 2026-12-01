Traducerea cu Launchpad și Poedit
=================================

Traducerile aplicațiilor Linux Mint pot fi realizate online, în Launchpad, sau
local, prin editarea fișierelor PO. În ambele cazuri, contribuțiile trebuie
verificate și trimise proiectului potrivit. Consultați mai întâi
:doc:`traduceri-stil`.

.. note::

   Acest ghid privește traducerea aplicațiilor Linux Mint. Contribuțiile la
   documentația comunității Linux Mint România sunt gestionate separat, prin
   GitHub, conform paginii :doc:`contribuie`.

Pregătirea contului
-------------------

Accesați `Launchpad <https://launchpad.net/>`_ și autentificați-vă. Dacă nu aveți
un cont, urmați procedura de înregistrare. În profil, configurați limbile pe
care le cunoașteți.

Deschideți `proiectul Linux Mint în Launchpad
<https://translations.launchpad.net/linuxmint>`_ și navigați către traducerile
proiectului. Selectați limba română din lista limbilor, apoi identificați echipa
responsabilă și solicitați aderarea dacă este necesar.

Drepturile de editare și aprobare depind de permisiunile proiectului și ale
echipei. Un utilizator poate avea posibilitatea de a propune traduceri fără să
le poată aproba. Nu este necesar să aveți drepturi de revizor pentru a propune
corecturi acolo unde proiectul acceptă sugestii.

Traducerea online
-----------------

Alegeți un șablon al aplicației pe care doriți să o traduceți. Verificați că
lucrați în limba română și în seria potrivită a proiectului. Filtrați textele
netraduse sau cele care necesită revizuire, în funcție de activitatea dorită.

Pentru fiecare text, citiți originalul, traducerea existentă, sugestiile și
comentariile de context. Introduceți traducerea și salvați-o folosind opțiunea
pusă la dispoziție de Launchpad. Dacă aveți drepturi de revizor, verificați
atent propunerile înainte de aprobare. În caz contrar, lăsați propunerea să
urmeze procesul de revizuire al echipei.

Lucrul local cu Poedit
----------------------

Fișierele ``.pot`` conțin șabloanele textelor de tradus, iar fișierele ``.po``
conțin textele originale și traducerile unei limbi. Pentru traducerea locală,
aveți nevoie de fișierul PO al limbii române, corespunzător aplicației alese.

Descărcarea fișierului
~~~~~~~~~~~~~~~~~~~~~~

În pagina de traducere a aplicației, utilizați opțiunea ``Download translation``
și solicitați formatul PO. Launchpad poate trimite legătura de descărcare prin
e-mail. Dacă primiți o arhivă, extrageți fișierul înainte de editare.

Păstrați o copie nemodificată a fișierului descărcat. Notați numele aplicației,
seria și limba, pentru a evita încărcarea ulterioară în alt proiect.

Instalarea și editarea
~~~~~~~~~~~~~~~~~~~~~~

În Linux Mint, instalați Poedit din Managerul de aplicații sau din terminal:

.. code-block:: bash

   sudo apt install poedit

Deschideți fișierul PO în Poedit. Parcurgeți textele care necesită traducere sau
corectură, ținând cont de context. Folosiți verificarea disponibilă în editor și
salvați fișierul. Nu modificați textele originale sau identificatorii pentru
a rezolva o problemă care ține de traducere.

Înainte de încărcare, efectuați verificările din
:doc:`traduceri-verificare`. Dacă între timp alte persoane au modificat
traducerile online, comparați schimbările și evitați suprascrierea contribuțiilor
lor cu o copie veche.

Trimiterea traducerilor
~~~~~~~~~~~~~~~~~~~~~~~

Reveniți la același șablon și la aceeași limbă în Launchpad. Dacă aveți acces
la opțiunea ``Upload translation``, selectați fișierul verificat și trimiteți-l.
Urmăriți rezultatul în coada de import. Un fișier în așteptarea revizuirii nu
este neapărat respins; poate necesita intervenția unui membru autorizat.

Dacă nu aveți drepturi de încărcare sau aprobare, coordonați trimiterea cu echipa
de traducere. Nu încercați să ocoliți procesul de revizuire.

Traducerile acceptate ajung în pachetele distribuite de proiect după integrarea
lor; salvarea unei traduceri în Launchpad nu înseamnă că ea apare imediat pe
calculatoarele utilizatorilor.

Surse și informații suplimentare
--------------------------------

Acest ghid pornește de la articolul comunității „Traducere Linux Mint folosind
Launchpad și POEdit”, publicat la 16 ianuarie 2026, și este redactat independent
pe baza fluxului descris în referințele tehnice de mai jos:

* `Linux Mint Translation Guide – Using Launchpad
  <https://linuxmint-translation-guide.readthedocs.io/en/latest/translate.html>`_
* `Linux Mint Translation Guide – Localization
  <https://linuxmint-translation-guide.readthedocs.io/en/latest/l10n.html>`_
* `Poedit <https://poedit.net/>`_

Denumirile opțiunilor Launchpad sunt păstrate în engleză pentru identificare.
Disponibilitatea lor depinde de interfața și permisiunile contului.
