Verificarea imaginii ISO
========================

Verificarea imaginii ISO vă permite să depistați o descărcare deteriorată și să confirmați că imaginea corespunde celei publicate de Linux Mint. Efectuați verificarea înainte de a crea stickul USB.

Pregătirea fișierelor
---------------------

În același director păstrați imaginea ISO și fișierele ``sha256sum.txt`` și ``sha256sum.txt.gpg`` ale aceleiași versiuni. Ghidul :doc:`descarcare` explică unde le găsiți. Nu editați aceste fișiere.

Integritatea se verifică prin compararea unei sume SHA256. Autenticitatea se verifică prin semnătura digitală a listei de sume. O sumă corectă dintr-o listă falsificată nu este suficientă.

Metoda simplă pe Linux Mint
---------------------------

În managerul de fișiere faceți clic dreapta pe imaginea ISO și selectați **Verifică** (Verify), dacă opțiunea este disponibilă. Urmați indicațiile aplicației. Puteți porni același instrument din terminal, deschis în directorul descărcării::

   mint-iso-verify linuxmint.iso

Înlocuiți ``linuxmint.iso`` cu numele exact al imaginii. Așteptați rezultatul ambelor verificări.

.. figure:: images/verify.png
   :alt: Instrumentul Linux Mint de verificare a imaginilor ISO
   :align: center

   Instrumentul Linux Mint de verificare a imaginilor ISO.

Verificarea manuală pe Linux sau Windows
----------------------------------------

Pe Linux, deschideți directorul care conține fișierele în managerul de fișiere, apoi alegeți deschiderea unui terminal în acel director. Pe Windows instalați `Gpg4win <https://www.gpg4win.org/>`_ pentru verificarea semnăturii. Deschideți apoi PowerShell în directorul descărcărilor. Dacă nu recunoaște comanda ``gpg``, închideți și redeschideți terminalul după instalare.

Pasul 1: identificați cheia de semnare
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

În terminalul Linux sau PowerShell executați::

   gpg --keyserver hkps://keyserver.ubuntu.com:443 --recv-keys 27DEB15644C6B3CF3BD7D291300F846BA25BAE09
   gpg --fingerprint 27DEB15644C6B3CF3BD7D291300F846BA25BAE09

Amprenta completă a cheii Linux Mint pentru imaginile standard, conform sursei verificate la redactare, este::

   27DE B156 44C6 B3CF 3BD7 D291 300F 846B A25B AE09

Dacă amprenta nu coincide sau cheia nu poate fi importată, opriți verificarea. Pentru imagini vechi, LMDE sau o eventuală schimbare a cheii, confirmați cheia aplicabilă imaginii respective; nu acceptați o cheie necunoscută doar după nume.

Pasul 2: verificați semnătura listei
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Executați pe oricare dintre cele două sisteme::

   gpg --verify sha256sum.txt.gpg sha256sum.txt

Verificați dacă GPG raportează o semnătură validă (Good signature) și dacă identifică cheia verificată anterior. Un avertisment că nu ați certificat personal cheia nu este același lucru cu o semnătură invalidă. Nu ignorați erorile de semnătură, cheia necunoscută sau revocată.

Pasul 3: comparați suma imaginii
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Pe Linux executați::

   sha256sum --ignore-missing -c sha256sum.txt

Rezultatul pentru fișierul ISO pe care îl folosiți trebuie să fie OK. Dacă acesta nu apare în rezultat, verificați numele și versiunea fișierelor. Nu interpretați lipsa lui ca succes.

Pe Windows executați în PowerShell::

   Get-FileHash -Algorithm SHA256 -Path .\linuxmint.iso

Înlocuiți numele exemplului cu numele exact al fișierului. Deschideți ``sha256sum.txt`` cu Notepad și căutați linia cu același nume de ISO. Comparați toate cele 64 de caractere ale sumei; literele mari și mici nu schimbă valoarea hexazecimală.

Pe macOS puteți calcula suma cu ``shasum -a 256 linuxmint.iso`` și verifica semnătura cu GPG instalat separat.

Rezultatul verificării
----------------------

Dacă semnătura sau suma nu este validă, nu utilizați imaginea. Verificați dacă ați descărcat fișierele din aceeași versiune, apoi descărcați din nou dacă este necesar. Dacă ambele verificări reușesc, continuați cu :doc:`usb`.
