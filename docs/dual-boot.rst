Linux Mint alături de Windows
=============================

O instalare cu pornire duală (dual boot) permite păstrarea ambelor sisteme, Linux Mint și Windows, pe același calculator. La pornire, puteți alege sistemul pe care doriți să îl utilizați. Procedura presupune modificarea spațiului de stocare și necesită o copie de rezervă verificată.

1. Verificări în Windows
------------------------

Apăsați Windows+R, introduceți ``msinfo32`` și apăsați Enter. În informațiile sistemului căutați **Mod BIOS** (BIOS Mode). Dacă apare UEFI, porniți și calculatorul de pe stickul Linux Mint în modul UEFI. Nu schimbați modul de pornire al sistemului Windows.

Verificați criptarea în Setări, la Criptarea dispozitivului (Device encryption) sau BitLocker. Salvați cheia de recuperare într-un loc accesibil și din afara calculatorului. Dacă instalatorul nu poate utiliza spațiul din cauza criptării, nu continuați până când problema este clarificată. Nu modificați la întâmplare setările controlerului de stocare (RAID, RST, VMD sau AHCI): Windows poate înceta să pornească.

2. Pregătiți spațiul liber
--------------------------

Pentru un singur disc, reduceți partiția Windows din Windows, nu prin ștergerea partițiilor din instalator:

1. Apăsați Windows+X și deschideți Gestionare discuri (Disk Management).
2. Identificați volumul Windows (de obicei C:) după dimensiune. Verificați că aveți suficient spațiu liber și pentru Windows după reducere.
3. Faceți clic dreapta pe volum și selectați Micșorare volum (Shrink Volume). Introduceți dimensiunea spațiului pe care doriți să îl eliberați. Ca exemplu, 102400 MB, în dialogul Windows, corespund aproximativ unui spațiu de 100 GiB.
4. Confirmați și lăsați spațiul rezultat **Nealocat** (Unallocated). Nu creați o partiție NTFS (sistemul de fișiere utilizat de Windows) în acest spațiu.

Pentru un disc separat destinat Linux Mint, nu este necesară reducerea volumului Windows. Identificați clar discul separat. Nu ștergeți partițiile EFI, de recuperare sau de sistem Windows.

Dacă Windows nu permite reducerea suficientă, opriți-vă. Nu utilizați programe de partiționare care promit să ocolească restricțiile unui volum criptat.

Exemplu: pe un SSD de 500 GB cu Windows instalat, dacă Gestionare discuri permite reducerea volumului cu aproximativ 100 GB, lăsați acea zonă nealocată. Nu presupuneți că puteți reduce partiția C: cu întreaga cantitate de spațiu liber afișată; fișierele de sistem și criptarea pot limita operațiunea. Verificați copia de rezervă și pornirea Windows după reducere, înainte de a începe instalarea Linux Mint.

3. Opriți complet Windows
-------------------------

Dacă intenționați să accesați fișierele Windows din Linux, dezactivați pornirea rapidă (Fast Startup). În Panoul de control (Control Panel), deschideți Opțiuni de alimentare (Power Options), apoi opțiunea de alegere a acțiunii butoanelor de alimentare (Choose what the power buttons do). Apăsați opțiunea de modificare a setărilor momentan indisponibile (Change settings that are currently unavailable) și debifați Activare pornire rapidă (Turn on fast startup), dacă apare. Salvați modificarea. Pentru o oprire completă imediată puteți executa ``shutdown /s /t 0`` după salvarea fișierelor.

Nu modificați fișierele de pe partițiile Windows cât timp Windows este în hibernare. Dacă Linux semnalează că partiția NTFS nu poate fi montată în siguranță pentru scriere, reveniți în Windows și opriți-l complet.

4. Instalați Linux Mint
-----------------------

Porniți calculatorul de pe stick conform :doc:`ghidului de creare a stickului USB <usb>` și deschideți instalatorul. La alegerea tipului de instalare, căutați opțiunea de instalare alături de Windows. Verificați discul și spațiul propus. Dacă vi se oferă un control pentru ajustarea dimensiunii partițiilor, asigurați-vă că Windows rămâne cu suficient spațiu.

.. warning::

   Nu selectați Șterge discul și instalează Linux Mint (Erase disk and install Linux Mint). Această opțiune șterge discul selectat, inclusiv Windows dacă se află pe acesta. Dacă instalatorul nu identifică Windows sau nu oferă o alegere clară, anulați și cereți ajutor pe forum. Nu încercați partiționarea manuală fără identificarea sigură a tuturor partițiilor.

Dacă opțiunea automată nu apare, partiționarea manuală este posibilă doar după identificarea sigură a zonei nealocate și a partiției EFI existente. În acest caz consultați explicațiile din :doc:`ghidul de instalare <instalare>`. Partiția de sistem (ext4, cu punctul de montare ``/``) trebuie creată în spațiul destinat Linux Mint; partiția EFI Windows se poate reutiliza fără formatare. Nu formatați partițiile NTFS, de recuperare sau EFI existente.

Continuați cu configurarea contului și finalizarea conform :doc:`ghidului de instalare <instalare>`.

5. Verificați ambele sisteme
----------------------------

După scoaterea stickului ar trebui să puteți alege între Linux Mint și Windows prin meniul de pornire, în funcție de configurație. Porniți fiecare sistem, verificați accesul la documente, apoi reporniți.

Dacă pornește direct Windows, deschideți meniul UEFI temporar și căutați intrarea Linux Mint, care se poate numi ``ubuntu``. Dacă pornește doar Linux Mint, testați intrarea Windows Boot Manager din același meniu. Nu ștergeți intrări EFI și nu reinstalați GRUB fără a identifica situația. Păstrați copiile de rezervă și consultați articolul „:doc:`depanare`” dacă nu puteți porni ambele sisteme.
