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

Sesiunea live este mai lentă decât sistemul instalat și unele instrumente, de exemplu Timeshift sau Managerul de actualizări, nu funcționează la fel. Nu interpretați acest lucru ca o defecțiune. Contul temporar este ``mint``; dacă sesiunea live solicită o parolă pentru acest cont, încercați Enter fără a introduce o parolă. Acest lucru nu se aplică sistemului instalat.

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

Dacă instalatorul oferă conectarea la o rețea Wi-Fi, selectați rețeaua proprie, introduceți parola și confirmați. Dacă folosiți cablu, conexiunea poate fi deja activă. Instalarea de bază se poate face și fără internet; unele componente vor trebui instalate ulterior.

.. figure:: images/installer-internet.png
   :alt: Ecranul de conectare la o rețea Wi-Fi
   :align: center

   Ecranul de conectare la o rețea Wi-Fi.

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

Criptarea întregului disc poate apărea în opțiunile avansate. Aceasta protejează datele când calculatorul este oprit; la pornire vi se poate cere o parolă înainte de autentificarea în sistem. În unele versiuni, tastatura poate fi încă în aranjamentul american (en_US) în acel moment, iar anumite combinații cu drivere NVIDIA pot necesita atenție suplimentară. Dacă activați criptarea, păstrați parola sau cheia de recuperare într-un loc sigur, verificați tastatura și înțelegeți cum veți accesa copiile de rezervă. Dacă pierdeți cheia, datele criptate pot deveni inaccesibile. Nu toate versiunile oferă aceleași opțiuni.

Partiționare manuală: opțiunea Altceva
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Un disc fizic (SSD sau HDD) poate fi împărțit în mai multe partiții. O partiție este o zonă de stocare, iar sistemul de fișiere stabilește cum sunt organizate datele în acea zonă. În Linux, punctul de montare este directorul prin care accesați conținutul unei partiții.

Alegeți **Altceva** (Something else) dacă doriți să stabiliți personal partițiile. Pentru o primă instalare pe un disc dedicat, varianta automată este mai simplă și mai sigură.

.. figure:: images/installer-partitions.png
   :alt: Lista discurilor și partițiilor din instalator
   :align: center

   Exemplu de ecran pentru partiționare manuală. Nu copiați numele discurilor din imagine.

Identificarea discului
^^^^^^^^^^^^^^^^^^^^^^

În listă pot apărea nume precum ``/dev/sda`` (un disc SATA) sau ``/dev/nvme0n1`` (un SSD NVMe). Partițiile lor pot apărea ca ``/dev/sda1`` ori ``/dev/nvme0n1p1``. Aceste nume sunt exemple, nu destinații universale. Comparați modelul și capacitatea din aplicația Discuri, conform :doc:`pregatire`. Dacă discul conține Windows, nu ștergeți partițiile acestuia.

Partiția de sistem (rădăcină)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Linux Mint trebuie să aibă o partiție montată în ``/``. Acest simbol desemnează rădăcina sistemului de fișiere, nu directorul personal al administratorului.

1. Selectați spațiul nealocat de pe discul destinat Linux Mint și apăsați butonul de adăugare (de obicei ``+``). Dacă folosiți o partiție existentă destinată sistemului, selectați-o și folosiți Change (Modifică).
2. Alocați spațiu pentru sistem. O instalare de bază ocupă aproximativ 15 GB, dar actualizările și aplicațiile au nevoie de spațiu suplimentar. Sunt recomandați 100 GB dacă discul permite; nu este o dimensiune minimă obligatorie.
3. La sistemul de fișiere (Use as), alegeți **Ext4 journaling file system**. Ext4 este alegerea obișnuită pentru o instalare Linux Mint.
4. La Mount point (Punct de montare), selectați ``/``. Pentru o partiție nouă de sistem confirmați formatarea. Dacă reutilizați o partiție, formatați numai dacă sunteți sigur că datele ei pot fi șterse.

.. figure:: images/installer-partition.png
   :alt: Dialog de configurare a partiției ext4 și a punctului de montare rădăcină
   :align: center

   Exemplu de configurare a partiției de sistem.

Partiția de pornire EFI
^^^^^^^^^^^^^^^^^^^^^^^

Pe un calculator pornit în modul UEFI este necesară și o partiție de sistem EFI (ESP). Pentru un disc gol cu tabel GPT, puteți crea o partiție FAT32 de aproximativ 512 MB și o puteți marca drept EFI System Partition. Instalatorul o utilizează pentru ``/boot/efi``. În funcție de interfață, tipul EFI poate stabili automat punctul de montare. Dacă există deja o partiție EFI funcțională pe care o folosește Windows, selectați-o pentru reutilizare fără formatare. În modul BIOS tradițional regulile sunt diferite; BIOS cu GPT poate necesita o partiție mică BIOS Boot. Dacă nu cunoașteți modul de pornire, preferați instalarea automată sau solicitați ajutor.

Partiția pentru date personale
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Directorul ``/home`` conține fișierele și configurările fiecărui utilizator. Dacă doriți, creați o partiție ext4 separată și alegeți ``/home`` ca punct de montare. Alocați-i spațiul necesar documentelor, fotografiilor și descărcărilor. Dacă nu creați această partiție, directorul personal se va afla pe partiția ``/`` și sistemul va funcționa normal.

La o reinstalare, o partiție ``/home`` existentă poate fi reutilizată fără formatare. Faceți întotdeauna o copie de rezervă înainte, chiar dacă intenționați să păstrați datele.

Spațiul swap
^^^^^^^^^^^^

Swap este spațiu pe disc folosit ca rezervă pentru memorie și, în anumite configurații, pentru hibernare. Poate fi un fișier de swap în sistem sau o partiție dedicată (tipul swap area, fără punct de montare). Dacă preferați o partiție dedicată, o valoare orientativă este dimensiunea memoriei RAM. Pentru o instalare care folosește un fișier swap, partiția separată nu este obligatorie. Hibernarea necesită spațiu suficient și configurare compatibilă; simpla creare a swap-ului nu activează automat hibernarea.

Exemplu pentru un SSD gol de 500 GB, în UEFI
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

.. list-table:: Exemplu orientativ, fără Windows și fără date de păstrat
   :header-rows: 1
   :widths: 32 28 40

   * - Destinație
     - Tip
     - Spațiu orientativ
   * - Pornire EFI
     - FAT32 / ESP
     - 512 MB
   * - Sistem ``/``
     - ext4
     - 100 GB
   * - Swap (opțional)
     - swap
     - 8 GB, exemplu pentru 8 GB RAM
   * - Date ``/home``
     - ext4
     - Restul spațiului

Exemplul nu trebuie aplicat unui disc care conține Windows sau date importante. Dacă nu doriți o partiție home separată, puteți aloca spațiul rămas partiției rădăcină. Nu creați un tabel de partiții nou pe un disc utilizat: operațiunea poate face partițiile existente inaccesibile.

.. warning::

   Înainte de apăsarea butonului Install Now (Instalează acum), verificați dispozitivul, punctele de montare și coloana Format. Formatați numai partițiile destinate ștergerii. Dacă instalatorul solicită alegerea dispozitivului pentru încărcătorul de pornire, confirmați discul potrivit configurației; în UEFI verificați în special partiția EFI. Nu ghiciți.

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

Alegeți autentificarea cu parolă, în special dacă folosiți un laptop sau un calculator partajat. Aceeași parolă va fi solicitată de regulă și pentru operațiuni administrative. Dacă instalatorul oferă opțiunea de criptare a directorului personal (Encrypt my home folder), aceasta protejează datele personale, nu întregul disc. Analizați dacă vă este necesară și păstrați datele de recuperare în siguranță.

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

Instalarea pentru altă persoană (OEM)
-------------------------------------

Dacă pregătiți un calculator pentru vânzare sau pentru alt utilizator, iar meniul stickului oferă **OEM install**, puteți lăsa configurarea contului final în sarcina viitorului proprietar. Pentru calculatorul propriu, folosiți instalarea normală.

1. Porniți stickul în modul OEM și instalați Linux Mint pe discul destinat.
2. După repornire, intrați în contul temporar și configurați numai setările necesare.
3. Când ați terminat, deschideți Prepare for shipping to end user (Pregătire pentru utilizatorul final), confirmați și opriți calculatorul.
4. La următoarea pornire, proprietarul își va crea propriul cont și va alege limba, tastatura și fusul orar.

.. figure:: images/oem.png
   :alt: Sesiunea temporară de pregătire OEM
   :align: center

   Exemplu de pregătire a calculatorului înainte de predare.

.. figure:: images/oem-user.png
   :alt: Configurarea contului de către proprietarul calculatorului
   :align: center

   Exemplu de configurare a contului final.

Nu folosiți modul OEM ca metodă de păstrare a datelor unui proprietar anterior. Dacă predați calculatorul, asigurați-vă separat că datele vechi sunt șterse în mod corespunzător.
