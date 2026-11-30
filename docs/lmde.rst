Linux Mint Debian Edition (LMDE)
================================

LMDE este ediția Linux Mint bazată pe Debian. Are același mediu desktop Cinnamon ca ediția principală, însă folosește alte depozite de pachete și un instalator diferit. Dacă încercați Linux Mint pentru prima dată și nu aveți un motiv să alegeți Debian, ediția standard Cinnamon rămâne o alegere potrivită.

.. note::

   Acest ghid descrie LMDE 7 (Gigi), bazat pe Debian 13 (Trixie), și calea oficială de actualizare de la LMDE 6 pe 64 de biți. Informațiile au fost verificate în sursele oficiale; instalarea și actualizarea nu au fost testate practic în cadrul acestei revizii.

Descărcarea și pregătirea calculatorului
----------------------------------------

1. Salvați datele importante pe un dispozitiv separat, conform :doc:`backup`.
2. Accesați `pagina oficială LMDE <https://www.linuxmint.com/download_lmde.php>`_ și citiți `notele versiunii LMDE 7 <https://www.linuxmint.com/rel_gigi.php>`_. LMDE 7 este disponibil numai pentru procesoare x86 pe 64 de biți.
3. Descărcați imaginea ISO și, din directorul aceleiași versiuni LMDE de pe serverul ales, fișierele ``sha256sum.txt`` și ``sha256sum.txt.gpg``. Verificați integritatea și autenticitatea conform :doc:`ghidului de verificare <verificare>`; confirmați cheia aplicabilă imaginii LMDE în sursa oficială.
4. Creați stickul USB conform :doc:`ghidului de creare a stickului <usb>` și porniți calculatorul de pe acesta.
5. În sesiunea live, verificați rețeaua, sunetul, afișajul și perifericele. Dacă vi se cere autentificarea, utilizatorul este ``mint``, iar parola este goală (apăsați Enter).

Instalarea LMDE
---------------

Deschideți instalatorul de pe desktop. Selectați limba, dispunerea tastelor, fusul orar și completați datele contului de utilizator atunci când sunt solicitate. Ordinea ecranelor și opțiunile pot diferi de cele din ghidul edițiilor bazate pe Ubuntu.

Pentru un disc destinat exclusiv LMDE, puteți folosi partiționarea automată oferită de instalator. Verificați atent discul ales: dacă selectați ștergerea întregului disc, toate datele și sistemele existente de pe acesta se pierd.

Dacă doriți să păstrați Windows sau alte partiții, nu utilizați ștergerea discului. Pregătiți spațiul nealocat și verificați modul de pornire UEFI conform :doc:`dual-boot`. Folosiți partiționarea manuală doar dacă înțelegeți ce partiții modificați.

* Partiția pentru sistem trebuie montată la ``/``; ext4 este o alegere potrivită pentru o instalare obișnuită. Alocați suficient spațiu pentru sistem, aplicații și actualizări.
* În modul UEFI, folosiți o partiție EFI FAT32 montată la ``/boot/efi``. Dacă reutilizați partiția EFI a Windows, nu o formatați.
* Opțional, puteți folosi o partiție separată montată la ``/home`` pentru date și configurări personale.
* Instalatorul LMDE 7 poate activa automat toate partițiile swap găsite în timpul partiționării manuale. Verificați configurația dacă aveți mai multe sisteme instalate. Nu modificați volume LVM existente fără a înțelege consecințele.

.. warning::

   Nu confirmați formatarea sau ștergerea unei partiții până când nu sunteți sigur că nu conține date pe care doriți să le păstrați. Dacă rezumatul instalatorului nu este clar, opriți-vă și cereți ajutor pe forum.

Verificați rezumatul instalării, confirmați numai modificările dorite, așteptați finalizarea și reporniți calculatorul. Scoateți stickul USB atunci când este necesar și verificați că sistemul pornește corect.

După instalare
--------------

Configurați copiile de rezervă și Timeshift, apoi instalați actualizările disponibile prin Administratorul de actualizări. Ghidurile despre :doc:`aplicații <aplicatii>`, :doc:`fișiere <fisiere>`, :doc:`copii de rezervă <backup>` și :doc:`Timeshift <timeshift>` oferă explicații generale utile și pentru LMDE.

Nu adăugați depozite Ubuntu sau PPA destinate Ubuntu în LMDE. Când descărcați un pachet DEB din altă sursă, verificați dacă este destinat versiunii Debian pe care se bazează LMDE. Nu presupuneți că Administratorul de drivere sau instrumentele de gestionare a nucleului din ediția Ubuntu sunt disponibile în aceeași formă. Pentru probleme hardware, identificați mai întâi dispozitivul cu ``inxi -G`` sau ``inxi -N`` și cereți instrucțiuni specifice LMDE.

Actualizarea de la LMDE 6 la LMDE 7
-----------------------------------

Aceasta este o actualizare majoră, nu o actualizare obișnuită a aplicațiilor. Verificați sistemul înainte de a continua::

   cat /etc/linuxmint/info
   dpkg --print-architecture

Pentru această procedură trebuie să aveți LMDE 6 (Faye) și arhitectura ``amd64``. Nu se poate actualiza LMDE 6 pe 32 de biți la LMDE 7; dacă procesorul acceptă 64 de biți, instalați sistemul de la zero după salvarea datelor. Nu folosiți această procedură pentru edițiile Linux Mint bazate pe Ubuntu.

Instalați actualizările existente, creați un instantaneu Timeshift și salvați separat fișierele personale. Asigurați-vă că aveți spațiu liber, internet stabil și alimentare neîntreruptă. Apoi instalați și porniți instrumentul oficial de actualizare::

   sudo apt update
   sudo apt install mintupgrade
   sudo mintupgrade

Prima comandă reîncarcă lista pachetelor, a doua instalează instrumentul, iar ultima îl pornește cu drepturi administrative. Citiți verificările și rezolvați problemele semnalate înainte de a continua. Nu închideți calculatorul în timpul operațiunii.

Numai după confirmarea reușitei actualizării, dezinstalați instrumentul și reporniți::

   sudo apt remove mintupgrade
   sudo reboot

Verificați din nou versiunea, actualizările și dispozitivele. Păstrați copiile de rezervă. Dacă actualizarea eșuează, nu schimbați manual depozitele și nu forțați instalarea pachetelor; cereți ajutor.

Referințe pentru această procedură: `anunțul oficial de actualizare LMDE 6 → 7 <https://blog.linuxmint.com/?p=4923>`_ și `notele LMDE 7 <https://www.linuxmint.com/rel_gigi.php>`_.
