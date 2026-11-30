Linux Mint alături de Windows
=============================

Prin instalarea în dual boot, Linux Mint și Windows rămân pe calculator, iar la pornire puteți alege unul dintre ele. Procedura presupune modificarea spațiului de stocare și necesită o copie de rezervă verificată.

1. Verificări în Windows
------------------------

Apăsați Windows+R, introduceți ``msinfo32`` și apăsați Enter. În informațiile sistemului căutați **BIOS Mode** (Mod BIOS). Dacă apare UEFI, porniți și stickul Linux Mint în UEFI. Nu schimbați modul de pornire al Windows.

Verificați criptarea în Setări, la Device encryption sau BitLocker. Salvați cheia de recuperare într-un loc accesibil și din afara calculatorului. Dacă instalatorul nu poate utiliza spațiul din cauza criptării, nu continuați până când problema este clarificată. Nu modificați la întâmplare modul RAID/RST/VMD/AHCI: Windows poate înceta să pornească.

2. Pregătiți spațiul liber
--------------------------

Pentru un singur disc, reduceți partiția Windows din Windows, nu prin ștergerea partițiilor din instalator:

1. Apăsați Windows+X și deschideți Disk Management (Gestionare discuri).
2. Identificați volumul Windows (de obicei C:) după dimensiune. Verificați că aveți suficient spațiu liber și pentru Windows după reducere.
3. Faceți clic dreapta pe volum și selectați Shrink Volume (Micșorare volum). Introduceți dimensiunea de eliberat. Ca exemplu, 102400 MB înseamnă aproximativ 100 GiB.
4. Confirmați și lăsați spațiul rezultat **Unallocated** (Nealocat). Nu creați un volum NTFS nou în acest spațiu.

Pentru un disc separat destinat Linux Mint, nu este necesară reducerea volumului Windows. Identificați clar discul separat. Nu ștergeți partițiile EFI, de recuperare sau de sistem Windows.

Dacă Windows nu permite reducerea suficientă, opriți-vă. Nu utilizați programe de partiționare care promit să ocolească restricțiile unui volum criptat.

Exemplu: pe un SSD de 500 GB cu Windows instalat, dacă Gestionare discuri permite reducerea volumului cu aproximativ 100 GB, lăsați acea zonă nealocată. Nu presupuneți că tot spațiul liber afișat în C: poate fi micșorat; fișierele de sistem și criptarea pot limita operațiunea. Verificați copia de rezervă și pornirea Windows după reducere, înainte de a începe instalarea Linux Mint.

3. Opriți complet Windows
-------------------------

Dacă intenționați să accesați fișierele Windows din Linux, dezactivați Fast Startup: Control Panel → Power Options → Choose what the power buttons do → Change settings that are currently unavailable → debifați Turn on fast startup, dacă opțiunea apare. Salvați modificarea. Pentru o oprire completă imediată puteți executa ``shutdown /s /t 0`` după salvarea fișierelor.

Nu accesați în mod scriere partițiile Windows hibernate. Dacă Linux semnalează că volumul NTFS este într-o stare nesigură, reveniți în Windows și opriți-l complet.

4. Instalați Linux Mint
-----------------------

Porniți stickul conform :doc:`usb` și deschideți instalatorul. La alegerea tipului de instalare, căutați opțiunea de instalare alături de Windows. Verificați discul și spațiul propus. Dacă vi se oferă un selector de dimensiune, asigurați-vă că Windows rămâne cu suficient spațiu.

.. warning::

   Nu selectați Erase disk and install Linux Mint. Această opțiune șterge discul selectat, inclusiv Windows dacă se află pe acesta. Dacă instalatorul nu identifică Windows sau nu oferă o alegere clară, anulați și cereți ajutor pe forum. Nu încercați partiționarea manuală fără identificarea sigură a tuturor partițiilor.

Dacă opțiunea automată nu apare, partiționarea manuală este posibilă doar după identificarea sigură a zonei nealocate și a partiției EFI existente. În acest caz consultați explicațiile din :doc:`instalare`. Partiția rădăcină ext4 trebuie creată în spațiul destinat Linux Mint; partiția EFI Windows se poate reutiliza fără formatare. Nu formatați partițiile NTFS, de recuperare sau EFI existente.

Continuați cu configurarea contului și finalizarea conform :doc:`instalare`.

5. Verificați ambele sisteme
----------------------------

După scoaterea stickului ar trebui să puteți alege între Linux Mint și Windows prin meniul de pornire, în funcție de configurație. Porniți fiecare sistem, verificați accesul la documente, apoi reporniți.

Dacă pornește direct Windows, deschideți meniul UEFI temporar și căutați intrarea Linux Mint, care se poate numi ``ubuntu``. Dacă pornește doar Linux Mint, testați intrarea Windows Boot Manager din același meniu. Nu ștergeți intrări EFI și nu reinstalați GRUB fără a identifica situația. Păstrați copiile de rezervă și consultați :doc:`depanare` dacă nu puteți porni ambele sisteme.
