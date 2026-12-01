Verificarea traducerilor
========================

O traducere poate fi corectă lingvistic, dar să conțină erori care împiedică
aplicația să afișeze mesajul sau documentația să se genereze corect. Verificarea
tehnică și revizuirea textului trebuie efectuate înainte de trimitere.

Verificarea fișierelor PO
-------------------------

Pregătiți fișierul PO conform instrucțiunilor din :doc:`traduceri-launchpad`.
Creați un director pentru traducerile pe care doriți să le verificați:

.. code-block:: bash

   mkdir -p ~/translations

Copiați în acest director fișierele PO pe care doriți să le analizați. În Linux
Mint, instrumentul ``mint-check-translations`` face parte din pachetul
``mint-dev-tools``. Instalați-l din depozitele configurate ale sistemului:

.. code-block:: bash

   sudo apt install mint-dev-tools

Lansați instrumentul:

.. code-block:: bash

   mint-check-translations ~/translations

Instrumentul poate analiza mai multe fișiere din director și din subdirectoare.
Examinați problemele raportate, corectați fișierele în editor și repetați
verificarea. Dacă pachetul nu este disponibil în ediția sau versiunea utilizată,
consultați echipa de traducere; nu adăugați depozite incompatibile doar pentru
instalarea acestuia.

.. figure:: images/traduceri/verificare-traduceri.png
   :alt: Fereastra Translation Checker, cu textele originale, traducerile și coloana Issue.
   :align: center

   Exemplu de rezultat în Translation Checker: coloana „Issue” indică problema tehnică detectată. Captură din ghidul oficial Linux Mint, reprodusă în articolul comunității; exemplul folosește traduceri în limba neerlandeză.


.. important::

   Validarea tehnică nu garantează corectitudinea traducerii. Instrumentul nu
   înlocuiește verificarea sensului, gramaticii, ortografiei sau contextului.

Variabile și argumente
----------------------

Aplicațiile pot introduce dinamic valori în mesajele traduse. Dacă o variabilă
lipsește, este redenumită sau își schimbă tipul, afișarea mesajului poate eșua.
Identificați formatul utilizat și păstrați elementele tehnice ale originalului.

.. list-table:: Exemple de erori în variabile
   :header-rows: 1
   :widths: 34 34 32

   * - Original
     - Traducere problematică
     - Problemă
   * - ``Could not open %s``
     - ``Nu s-a putut deschide``
     - Argumentul ``%s`` lipsește.
   * - ``Found %d files``
     - ``Au fost găsite %s fișiere``
     - Tipul argumentului a fost schimbat.
   * - ``Welcome, %(name)s``
     - ``Bun venit, %(nume)s``
     - Identificatorul a fost tradus.
   * - ``Open {filename}``
     - ``Deschide {fisier}``
     - Numele câmpului a fost modificat.

În aceste exemple, păstrați argumentele ``%s``, ``%d``, ``%(name)s`` și
``{filename}`` exact așa cum sunt definite. Dacă mesajul conține mai multe
argumente, respectați regulile formatului respectiv. Verificați și secvențele
speciale, cum ar fi ``\n`` sau ``%%``, atunci când apar în text.

Pentru formele de plural, verificați toate variantele oferite de fișierul PO,
nu doar forma de singular. Traducerea trebuie să fie corectă și pentru valorile
numerice la care se aplică fiecare variantă.

Marcaje în documentația RST
---------------------------

Documentația reStructuredText folosește marcaje pentru comenzi, linkuri,
etichete și referințe. Când traduceți un document RST, modificați textul
vizibil fără să deteriorați sintaxa. Numele rolurilor, țintele referințelor,
adresele URL și indentarea trebuie păstrate dacă nu există un motiv tehnic
pentru schimbarea lor.

.. code-block:: rst

   :guilabel:`Open`
   :menuselection:`File --> Open`
   ``sudo apt update``
   `Linux Mint <https://linuxmint.com/>`_

Un exemplu de traducere, pentru o interfață în care etichetele sunt localizate:

.. code-block:: rst

   :guilabel:`Deschide`
   :menuselection:`Fișier --> Deschide`
   ``sudo apt update``
   `Linux Mint <https://linuxmint.com/>`_

Observați că marcajele, separatorul ``-->`` și comanda nu s-au schimbat. Dacă
interfața afișează eticheta în engleză, păstrați-o ca atare. De exemplu,
``Start Linux Mint`` trebuie indicat astfel atunci când aceasta este denumirea
afișată de meniul de pornire.

Nu corectați o informație factuală a documentului sursă doar în traducerea sa.
Propuneți corectura proiectului original pentru ca toate limbile să rămână
consecvente. Pentru contribuțiile originale la acest site, urmați separat
procedura descrisă în :doc:`contribuie`.

Verificare înainte de trimitere
-------------------------------

* Comparați sensul traducerii cu textul original.
* Verificați diacriticele, terminologia și adresarea conform
  :doc:`traduceri-stil`.
* Verificați variabilele, tipurile, formele de plural și marcajele tehnice.
* Rulați instrumentul de verificare și analizați toate problemele semnalate.
* Dacă este posibil, testați textul în aplicație sau documentul generat.
* Discutați formulările ambigue și trimiteți numai modificările intenționate.

Surse și informații suplimentare
--------------------------------

Ghid redactat pe baza articolului comunității „Verificarea traducerilor și
greșeli comune”, publicat la 16 ianuarie 2026. Exemplele tehnice sunt noi,
adaptate pentru limba română.

Referințe pentru verificare:

* `Linux Mint Translation Guide – Verify your translations
  <https://linuxmint-translation-guide.readthedocs.io/en/latest/verify.html>`_
* `GNU gettext – manual
  <https://www.gnu.org/software/gettext/manual/gettext.html>`_
