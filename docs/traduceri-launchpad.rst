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

.. note::

   Capturile de ecran de mai jos provin din ghidul de traducere Linux Mint,
   reprodus în articolul comunității din 16 ianuarie 2026. Ele ilustrează
   interfața din momentul realizării lor. Unele exemple sunt în Esperanto;
   pentru traducerile noastre, selectați limba română. Aspectul și denumirile
   opțiunilor pot diferi în interfața actuală.


Pregătirea contului
-------------------

Accesați `Launchpad <https://launchpad.net/>`_ și autentificați-vă. Dacă nu aveți
un cont, urmați procedura de înregistrare. În profil, configurați limbile pe
care le cunoașteți.

Deschideți `proiectul Linux Mint în Launchpad
<https://translations.launchpad.net/linuxmint>`_ și navigați către traducerile
proiectului. Selectați limba română din lista limbilor, apoi identificați echipa
responsabilă și solicitați aderarea dacă este necesar.

.. figure:: images/traduceri/launchpad-limbi.png
   :alt: Lista limbilor și starea traducerilor în Launchpad.
   :align: center

   Lista limbilor: selectați limba română pentru a vedea starea traducerilor.

.. figure:: images/traduceri/launchpad-sabloane.png
   :alt: Lista șabloanelor de traducere, cu legătura către echipa responsabilă evidențiată.
   :align: center

   Lista șabloanelor: legătura către echipa de traducere este încercuită. Exemplul din captură este pentru Esperanto.

.. figure:: images/traduceri/launchpad-echipa.png
   :alt: Pagina echipei de traducere, cu opțiunea Join the team evidențiată.
   :align: center

   Pagina echipei: folosiți opțiunea „Join the team” dacă este disponibilă pentru echipa limbii române.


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

.. figure:: images/traduceri/launchpad-editor.png
   :alt: Editorul Launchpad cu textul original, sugestii și câmpul New translation.
   :align: center

   Editorul de traducere: textul original și sugestiile apar deasupra câmpului „New translation”. „Reviewer mode” este destinat conturilor care au permisiuni de revizuire.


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

.. figure:: images/traduceri/launchpad-descarcare.png
   :alt: Opțiunea Download translation evidențiată în editorul Launchpad.
   :align: center

   Descărcarea traducerilor: selectați „Download translation”, apoi formatul PO.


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

.. figure:: images/traduceri/poedit-editor.png
   :alt: Editorul Poedit cu lista textelor originale și a traducerilor și câmpurile de editare.
   :align: center

   Poedit: selectați un text din listă, consultați originalul și editați traducerea în câmpul corespunzător.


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

.. figure:: images/traduceri/launchpad-incarcare.png
   :alt: Opțiunea Upload translation evidențiată în editorul Launchpad.
   :align: center

   Încărcarea traducerilor: opțiunea „Upload translation” permite trimiterea fișierului PO, dacă aveți drepturile necesare.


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
