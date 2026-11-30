Verificarea imaginii ISO
========================

Înainte să creați stickul USB, verificați dacă fișierul ISO este intact și dacă provine de la Linux Mint. O descărcare întreruptă sau o imagine modificată poate duce la erori de instalare ori poate pune în pericol calculatorul.

Sunt necesare două verificări diferite:

* **Integritatea:** algoritmul SHA256 calculează o sumă de control, reprezentată prin 64 de caractere hexazecimale, pe baza conținutului fișierului. Orice modificare a fișierului va produce, în practică, o sumă de control diferită.
* **Autenticitatea:** verificarea semnăturii digitale confirmă că lista sumelor de control SHA256 a fost semnată cu cheia oficială Linux Mint, dacă identitatea cheii a fost confirmată. Altfel, o listă falsificată ar putea conține suma de control a unei imagini ISO modificate.

Pregătiți fișierele
-------------------

Creați un director numit LinuxMint în Descărcări și salvați în el cele trei fișiere descrise în :doc:`ghidul de descărcare <descarcare>`: imaginea ``.iso``, ``sha256sum.txt`` și ``sha256sum.txt.gpg``. Descărcați ultimele două fișiere din directorul aceleiași versiuni de pe `serverul de descărcare <https://mirrors.kernel.org/linuxmint/stable/>`_. Pentru LMDE, folosiți directorul versiunii LMDE de pe serverul indicat în :doc:`lmde`, nu directorul ``stable``. Salvați fișierele ca atare, fără să le modificați sau să copiați textul într-un fișier nou.

Metoda simplă, dacă aveți deja Linux Mint
-----------------------------------------

Faceți clic dreapta pe fișierul ISO în managerul de fișiere și alegeți **Verifică** (Verify), dacă opțiunea este disponibilă. Instrumentul integrat verifică integritatea și autenticitatea imaginii. Se poate porni și dintr-un terminal deschis în directorul imaginii::

   mint-iso-verify linuxmint-22.3-cinnamon-64bit.iso

Numele imaginii este doar un exemplu. Înlocuiți-l cu numele complet al fișierului descărcat. Dacă aveți spații în nume, puneți-l între ghilimele. Așteptați confirmarea ambelor verificări.

.. note::

   Capturile din acest articol sunt ilustrative, preluate din ghidul oficial. Aspectul și denumirile pot varia în funcție de versiune și limbă.

.. figure:: images/verify.png
   :alt: Instrumentul de verificare a imaginii ISO
   :align: center

   Exemplu de verificare în Linux Mint.

Dacă utilizați Windows, macOS sau altă distribuție Linux, urmați metoda manuală de mai jos.

1. Deschideți terminalul în directorul corect
---------------------------------------------

* **Linux:** în managerul de fișiere deschideți directorul cu cele trei fișiere. Faceți clic dreapta într-o zonă liberă și alegeți Deschide în terminal (Open in Terminal), dacă este disponibil.
* **Windows:** instalați `Gpg4win <https://www.gpg4win.org/>`_ de la producător. În File Explorer deschideți directorul, tastați ``powershell`` în bara de adrese și apăsați Enter. Dacă ați instalat Gpg4win cu un terminal deja deschis, închideți-l și deschideți-l din nou.
* **macOS:** instalați GnuPG de la o sursă indicată pe `pagina proiectului GnuPG <https://gnupg.org/download/>`_ (de exemplu GPG Suite). Deschideți Terminal. Tastați ``cd`` urmat de un spațiu, trageți directorul din Finder în Terminal și apăsați Enter.

Comanda ``gpg --version`` trebuie să afișeze versiunea GnuPG. Dacă programul nu este disponibil, instalați-l înainte de a continua. Pe Linux Mint și distribuțiile bazate pe Debian îl puteți instala cu ``sudo apt install gnupg`` dacă lipsește.

2. Confirmați identitatea cheii de semnare
------------------------------------------

GnuPG (comanda ``gpg``) este un program care poate verifica semnături digitale. Nu trebuie să creați o cheie proprie. Veți importa cheia publică pe care echipa Linux Mint o folosește pentru verificarea imaginilor standard.

O cheie are o amprentă digitală (fingerprint), un identificator calculat din cheia publică. Amprenta publicată în `ghidul oficial Linux Mint <https://linuxmint-installation-guide.readthedocs.io/en/latest/verify.html#authenticity-check>`_ este::

   27DE B156 44C6 B3CF 3BD7 D291 300F 846B A25B AE09

Verificați amprenta și în sursa oficială înainte de a avea încredere în cheie. Pentru LMDE, imagini vechi sau dacă echipa schimbă cheia, confirmați cheia aplicabilă versiunii descărcate.

Importați cheia de pe serverul de chei publice. Comanda conține amprenta completă, fără spații; copiați-o ca atare după ce ați comparat-o cu sursa oficială::

   gpg --keyserver hkp://keys.openpgp.org:80 --recv-key 27DEB15644C6B3CF3BD7D291300F846BA25BAE09

Dacă serverul nu răspunde, puteți încerca alternativa::

   gpg --keyserver hkps://keyserver.ubuntu.com:443 --recv-keys 27DEB15644C6B3CF3BD7D291300F846BA25BAE09

Afișați amprenta cheii importate::

   gpg --fingerprint 27DEB15644C6B3CF3BD7D291300F846BA25BAE09

În rezultat trebuie să regăsiți exact amprenta de mai sus. De exemplu, GPG poate afișa o linie cu amprenta grupată, urmată de numele Linux Mint ISO Signing Key. Spațiile dintre grupuri sunt doar pentru lizibilitate. Nu este suficient ca numele cheii să conțină Linux Mint. Dacă amprenta diferă sau cheia nu se poate importa, nu continuați.

3. Verificați semnătura listei SHA256
-------------------------------------

Pe toate cele trei sisteme, executați::

   gpg --verify sha256sum.txt.gpg sha256sum.txt

Primul fișier este semnătura, al doilea este lista semnată. În rezultat căutați mesajul ``Good signature`` (semnătură validă) sau traducerea lui, și verificați că semnătura aparține cheii Linux Mint identificate anterior. GPG poate afișa și un avertisment privind nivelul de încredere atribuit cheii în configurația locală GnuPG. Acesta nu înseamnă automat o semnătură greșită: identitatea trebuie confirmată prin amprenta oficială.

Exemplu orientativ de rezultat reușit (data, versiunea GPG și limba mesajelor pot varia)::

   gpg: Good signature from "Linux Mint ISO Signing Key <root@linuxmint.com>"

Mesajul de mai sus, luat singur, nu dovedește identitatea semnatarului. Verificați și cheia indicată de GPG, comparând amprenta completă cu cea oficială. Dacă apare o subcheie de semnare, verificați că aparține cheii publice confirmate; dacă nu puteți stabili această legătură, cereți ajutor.

.. warning::

   Dacă apare ``BAD signature``, o eroare de cheie lipsă, expirată sau revocată ori nu puteți confirma cheia semnatară, nu folosiți imaginea până la clarificare. Nu marcați chei necunoscute drept de încredere pentru a elimina un avertisment.

4. Calculați suma de control SHA256 a imaginii descărcate
---------------------------------------------------------

Pe Linux::

   sha256sum -b linuxmint-22.3-cinnamon-64bit.iso

Pe Windows, în PowerShell::

   Get-FileHash -Algorithm SHA256 -Path .\linuxmint-22.3-cinnamon-64bit.iso

Pe macOS::

   shasum -a 256 linuxmint-22.3-cinnamon-64bit.iso

Înlocuiți numele din exemplu cu numele exact al fișierului descărcat. Calculul poate dura, fiind vorba de un fișier de câțiva GB. Deschideți lista ``sha256sum.txt`` într-un editor text și găsiți rândul cu exact același nume de fișier. Comparați toate cele 64 de caractere ale valorii calculate cu cele din listă; literele mari și mici sunt echivalente aici. Valorile trebuie să coincidă integral.

Pe Linux puteți folosi și verificarea automată a listei::

   sha256sum --ignore-missing -c sha256sum.txt

În acest caz, rezultatul trebuie să conțină explicit numele ISO și ``OK``. Absența fișierului din rezultat nu reprezintă o verificare reușită. De exemplu, pentru imaginea folosită în comenzile de mai sus, rezultatul așteptat este::

   linuxmint-22.3-cinnamon-64bit.iso: OK

5. Interpretați rezultatul
--------------------------

* **Semnătură validă și SHA256 identic:** puteți continua.
* **Semnătură validă, dar SHA256 diferit:** verificați dacă ați ales rândul corect. Dacă da, descărcați din nou imaginea ISO.
* **Semnătură invalidă sau identitate neconfirmată:** opriți-vă, chiar dacă SHA256 coincide. Verificați sursa și descărcați din nou fișierele originale.

După ce ambele verificări au reușit, continuați cu articolul „:doc:`usb`”.
