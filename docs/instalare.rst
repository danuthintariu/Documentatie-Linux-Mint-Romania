Instalarea Linux Mint
=====================

Acest ghid vă conduce de la pornirea stickului USB până la prima autentificare în sistemul instalat. Este destinat edițiilor Linux Mint bazate pe Ubuntu. Dacă doriți să păstrați Windows, pregătiți mai întâi calculatorul conform ghidului :doc:`dual-boot`.

Veți avea nevoie de stickul pregătit conform :doc:`usb`, de o copie de rezervă verificată și de acces la calculator pe durata instalării. Consultați :doc:`pregatire` înainte de orice modificare a discului.

Capturile sunt exemple reale în limba engleză, realizate cu versiuni diferite ale distribuției. Ordinea și denumirile ecranelor pot varia; urmați instrucțiunile pentru ecranul care apare efectiv, nu setările selectate în captură.

1. Porniți sistemul de pe stick
-------------------------------

Introduceți stickul și deschideți meniul de pornire al calculatorului, apoi alegeți dispozitivul USB. Dacă ați pregătit stickul pentru un calculator cu UEFI, alegeți intrarea UEFI corespunzătoare. După încărcare va apărea desktopul Linux Mint. Sistemul rulează temporar de pe stick (sesiune live), fără instalare pe disc.

.. figure:: images/cinnamon.png
   :alt: Desktopul Cinnamon în sesiunea live
   :align: center

   Desktopul Cinnamon în sesiunea live.

Testați tastatura, touchpadul, conexiunea la internet, sunetul și afișajul. Deschideți un browser pentru a verifica accesul la internet. Dacă apar probleme importante, rezolvați-le înainte de instalare. Modificările făcute în această sesiune nu sunt păstrate în mod normal după repornire. Nu salvați aici singura copie a unui document.

Când sunteți pregătit, faceți dublu clic pe pictograma **Install Linux Mint** de pe desktop.

2. Alegeți limba și tastatura
-----------------------------

Selectați **Română** în lista de limbi (în engleză, Romanian), apoi apăsați **Continuă** (Continue). Aceasta stabilește limba preferată pentru sistem și pentru aplicațiile care oferă traduceri.

.. figure:: images/installer-language.png
   :alt: Ecranul de alegere a limbii
   :align: center

   Ecranul de alegere a limbii.

La ecranul de configurare a tastaturii, selectați aranjamentul corespunzător tastelor fizice. De exemplu, pentru o tastatură britanică puteți alege English (UK), chiar dacă interfața sistemului este în română. Introduceți în câmpul de test litere și simboluri pe care le veți utiliza în parolă. Dacă acest ecran apare mai târziu, efectuați atunci verificarea.

.. figure:: images/installer-keyboard.png
   :alt: Alegerea și testarea aranjamentului tastaturii
   :align: center

   Alegerea și testarea aranjamentului tastaturii.

3. Configurați conexiunea și codecurile
---------------------------------------

Dacă instalatorul oferă conectarea la o rețea wireless, selectați rețeaua proprie, introduceți parola și confirmați. Dacă folosiți cablu, conexiunea poate fi deja activă. Instalarea de bază se poate face și fără internet; unele componente vor trebui instalate ulterior.

.. figure:: images/installer-internet.png
   :alt: Ecranul de conectare la o rețea wireless
   :align: center

   Ecranul de conectare la o rețea wireless.

Codecurile multimedia permit redarea unor formate audio și video suplimentare. Dacă doriți aceste componente și aveți acces la internet, bifați opțiunea **Install multimedia codecs**. Puteți instala codecurile și ulterior, conform :doc:`primii-pasi`.

.. figure:: images/installer-codecs.png
   :alt: Opțiunea de instalare a codecurilor multimedia
   :align: center

   Opțiunea de instalare a codecurilor multimedia.

4. Alegeți unde instalați sistemul
----------------------------------

Aceasta este etapa cu cel mai mare risc pentru date. Citiți integral opțiunile disponibile. Există trei situații obișnuite:

* **Șterge discul și instalează Linux Mint** (Erase disk and install Linux Mint): pentru un disc destinat exclusiv Linux Mint, ale cărui date pot fi șterse integral.
* **Instalează alături de Windows** (Install Linux Mint alongside Windows): numai dacă instalatorul identifică sistemul existent și oferă această opțiune. Urmați :doc:`dual-boot` pentru pregătirea spațiului și verificările necesare.
* **Altceva** (Something else): configurare manuală a partițiilor. Nu alegeți această opțiune pentru a încerca la întâmplare să recuperați un disc sau o instalare Windows nedetectată.

.. figure:: images/installer-install.png
   :alt: Exemplu de ecran de partiționare, cu opțiunea distructivă de ștergere a discului selectată
   :align: center

   Exemplu de ecran de partiționare, cu opțiunea distructivă de ștergere a discului selectată.

.. warning::

   Captura de mai sus nu este o recomandare de a șterge discul. Dacă păstrați date sau un alt sistem, nu confirmați această opțiune. O copie de rezervă verificată este obligatorie înainte de modificarea partițiilor.

Dacă instalați pe un disc gol sau pe unul care poate fi șters, selectați discul după model și capacitate. Dacă există mai multe unități identice și nu le puteți diferenția, opriți instalarea. Pentru un sistem obișnuit, lăsați instalatorul să creeze partițiile automat; acesta gestionează inclusiv partițiile de pornire necesare.

Opțiunile avansate pot include criptarea. Aceasta protejează datele când calculatorul este oprit, însă parola devine esențială pentru acces. Notați parola într-un loc sigur, verificați aranjamentul tastaturii înainte de confirmare și nu activați criptarea dacă nu puteți păstra cheia de acces în siguranță. Nu toate opțiunile sunt disponibile în fiecare versiune.

Apăsați butonul de continuare numai după ce ați verificat discul. Dacă apare un rezumat al partițiilor care urmează să fie modificate, verificați fiecare operațiune. Dacă o partiție pe care doriți să o păstrați apare marcată pentru formatare, anulați.

5. Configurați data și contul personal
--------------------------------------

Alegeți fusul orar pentru locul unde folosiți calculatorul. Pentru România selectați București (Bucharest). Dacă locuiți în altă țară, selectați ora locală corespunzătoare. Verificați din nou tastatura dacă instalatorul vă solicită acest lucru.

.. figure:: images/installer-timezone.png
   :alt: Selectarea fusului orar
   :align: center

   Selectarea fusului orar.

Completați câmpurile contului:

* Numele afișat: numele pe care doriți să îl vedeți la autentificare.
* Numele calculatorului: un identificator simplu, de exemplu ``mint-acasa``.
* Numele de utilizator: un nume scurt, fără spații sau diacritice, de exemplu ``alex``.
* Parola: o parolă puternică, pe care trebuie să o introduceți din nou pentru confirmare.

Alegeți autentificarea cu parolă, în special dacă folosiți un laptop sau un calculator partajat. Aceeași parolă va fi solicitată de regulă și pentru operațiuni administrative.

.. figure:: images/installer-user.png
   :alt: Formularul pentru configurarea contului de utilizator
   :align: center

   Formularul pentru configurarea contului de utilizator.

6. Finalizați instalarea
------------------------

Instalatorul copiază fișierele și configurează sistemul. Mențineți laptopul conectat la alimentare și nu scoateți stickul în această etapă. Dacă bara de progres pare să se oprească temporar, așteptați; dacă apare o eroare, notați mesajul exact.

.. figure:: images/installer-slideshow.png
   :alt: Copierea fișierelor în timpul instalării
   :align: center

   Copierea fișierelor în timpul instalării.

La mesajul de finalizare, alegeți **Restart Now** (Repornește acum). Scoateți stickul numai când vi se cere, apoi apăsați Enter dacă este indicat.

.. figure:: images/installer-finished.png
   :alt: Confirmarea finalizării și opțiunea de repornire
   :align: center

   Confirmarea finalizării și opțiunea de repornire.

După repornire, calculatorul trebuie să încarce Linux Mint de pe discul intern sau să afișeze meniul de alegere a sistemului. Dacă revine în sesiunea live, verificați că stickul a fost scos și că discul intern este selectat la pornire.

Autentificați-vă cu parola creată anterior. Dacă ați păstrat Windows, testați și pornirea acestuia înainte de a șterge copiile de rezervă.

Continuați cu :doc:`primii-pasi`. Dacă nu reușiți să porniți sistemul, consultați :doc:`depanare` înainte de a reinstala.
