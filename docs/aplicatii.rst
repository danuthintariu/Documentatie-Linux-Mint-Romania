Instalarea și eliminarea aplicațiilor
=====================================

Aplicațiile pentru Linux Mint se instalează de obicei din Managerul de aplicații, fără a căuta instalatoare pe internet. Există pachete native (APT) și aplicații Flatpak; ambele pot fi actualizate fără descărcarea manuală a fiecărei versiuni.

Instalarea din Managerul de aplicații
-------------------------------------

Căutați Software Manager (Manager de aplicații) în meniul desktopului. Introduceți numele aplicației în câmpul de căutare, de exemplu VLC. Deschideți rezultatul, verificați descrierea, sursa și tipul pachetului. Apăsați Install (Instalează) și confirmați dacă este cerută parola. După finalizare, căutați aplicația în meniul desktopului.

Dacă aceeași aplicație apare în mai multe variante, nu trebuie să le instalați pe ambele. Pachetul de sistem este o alegere bună când integrarea cu desktopul este importantă. Flatpak poate oferi o versiune diferită și permisiuni izolate, dar poate ocupa mai mult spațiu. Verificați proveniența aplicației în ambele cazuri.

Ce înseamnă APT și Flatpak
--------------------------

Un depozit de pachete (repository) este un server care distribuie programe și actualizări. APT este instrumentul de gestionare a pachetelor de sistem, de obicei cu extensia .deb. Managerul de aplicații folosește și Flatpak, un format cu un mediu separat de execuție. În lista aplicațiilor puteți vedea sursa și tipul pachetului. Dacă aveți de ales, verificați mai întâi varianta din depozitele Linux Mint.

Pachetele Snap nu sunt activate în mod implicit în edițiile standard Linux Mint moderne. Nu trebuie să schimbați această politică doar pentru a instala o aplicație care este disponibilă și ca pachet APT sau Flatpak.

Instalarea prin terminal (APT)
------------------------------

De exemplu, pentru VLC executați::

   sudo apt update
   sudo apt install vlc

Pentru a căuta un pachet folosiți ``apt search vlc``, iar pentru descriere ``apt show vlc``. Numele pachetului poate diferi de numele comercial al aplicației. Nu adăugați depozite necunoscute doar pentru a obține o versiune mai nouă.

Aplicații Flatpak
-----------------

Pentru lista aplicațiilor instalate folosiți::

   flatpak list --app

Pentru actualizare folosiți ``flatpak update``. Dacă o aplicație Flatpak nu poate accesa un director, verificați mai întâi dacă puteți alege acel director din dialogul de deschidere a fișierelor. Nu acordați acces la întregul sistem doar pentru a rezolva o problemă punctuală.

Fișiere DEB și AppImage
-----------------------

Uneori, producătorul oferă o aplicație direct ca fișier ``.deb``. Descărcați-o numai din sursa producătorului și verificați compatibilitatea cu baza Ubuntu a versiunii Mint. Un dublu clic poate deschide instalatorul de pachete; verificați dependențele înainte de confirmare. Un fișier AppImage este de obicei o aplicație portabilă: verificați sursa, acordați permisiunea de executare din Proprietăți și porniți-l dacă este compatibil. Actualizările acestor fișiere pot depinde de producător și nu sunt garantate de Managerul de actualizări.

Dezinstalarea
-------------

În Managerul de aplicații căutați programul instalat și selectați Remove (Elimină). În terminal, pentru exemplul VLC instalat prin APT, folosiți ``sudo apt remove vlc``. Citiți lista pachetelor care urmează să fie eliminate înainte de confirmare. Dezinstalarea nu garantează ștergerea tuturor setărilor personale ale aplicației. Salvați datele importante înainte de eliminare.

Nu rulați scripturi de instalare necunoscute cu sudo. Dacă aveți nevoie de o aplicație disponibilă numai pentru Windows, consultați :doc:`windows`.
