Instalarea și dezinstalarea aplicațiilor
========================================

Aplicațiile pentru Linux Mint se instalează de obicei din Managerul de aplicații, fără a căuta fișiere de instalare pe internet. Puteți instala aplicații din depozitele de pachete ale sistemului, gestionate prin APT, sau sub formă de pachete Flatpak. Ambele variante pot fi actualizate fără descărcarea manuală a fiecărei versiuni.

Instalarea din Managerul de aplicații
-------------------------------------

Căutați Managerul de aplicații (Software Manager) în meniul desktopului. Introduceți numele aplicației în câmpul de căutare, de exemplu VLC. Deschideți rezultatul, verificați descrierea, sursa și tipul pachetului. Apăsați Instalează (Install) și introduceți parola dacă vi se solicită. După finalizare, căutați aplicația în meniul desktopului.

Dacă aceeași aplicație apare în mai multe variante, nu trebuie să le instalați pe ambele. Pachetul de sistem este o alegere bună atunci când integrarea cu sistemul este importantă. Varianta Flatpak poate oferi o versiune diferită și poate limita accesul aplicației la fișierele și resursele sistemului, dar poate ocupa mai mult spațiu. Verificați proveniența aplicației în ambele cazuri.

Ce înseamnă APT și Flatpak
--------------------------

Un :term:`depozit de pachete <Depozit de pachete>` (repository) este o sursă organizată de pachete software și actualizări. APT gestionează pachetele de sistem în format ``.deb``. Flatpak este un sistem alternativ de distribuire și instalare a aplicațiilor, care le permite să ruleze într-un mediu cu acces controlat la restul sistemului. În lista aplicațiilor puteți vedea sursa și tipul pachetului. Dacă aveți de ales, verificați mai întâi varianta din depozitele Linux Mint.

Instalarea aplicațiilor prin Snap nu este activată în mod implicit în edițiile standard Linux Mint moderne. Nu trebuie să schimbați această politică doar pentru a instala o aplicație care este disponibilă și ca pachet din depozitele sistemului sau ca Flatpak.

Instalarea prin terminal (APT)
------------------------------

De exemplu, pentru VLC executați::

   sudo apt update
   sudo apt install vlc

Pentru a căuta un pachet folosiți ``apt search vlc``, iar pentru descriere ``apt show vlc``. Numele pachetului poate fi diferit de numele sub care cunoașteți aplicația. Nu adăugați depozite necunoscute doar pentru a obține o versiune mai nouă.

Aplicații Flatpak
-----------------

Pentru lista aplicațiilor instalate folosiți::

   flatpak list --app

Pentru actualizare folosiți ``flatpak update``. Dacă o aplicație Flatpak nu poate accesa un director, verificați mai întâi dacă puteți alege acel director din fereastra de deschidere a fișierelor. Nu acordați acces la întregul sistem doar pentru a rezolva o problemă punctuală.

Fișiere DEB și AppImage
-----------------------

Uneori, producătorul oferă o aplicație direct ca fișier ``.deb``. Descărcați-o numai din sursa producătorului și verificați compatibilitatea cu versiunea Ubuntu sau Debian pe care se bazează ediția Linux Mint instalată. Un dublu clic poate deschide instalatorul de pachete; verificați pachetele suplimentare necesare funcționării aplicației (dependențele) înainte de confirmare. Un fișier AppImage este de obicei o aplicație portabilă: verificați sursa, acordați permisiunea de executare din Proprietăți și porniți-l dacă este compatibil. Actualizarea aplicațiilor instalate astfel depinde de modul în care le distribuie producătorul. Unele pachete DEB adaugă un depozit de actualizări, în timp ce aplicațiile AppImage pot necesita descărcarea unei versiuni noi.

Dezinstalarea aplicațiilor
--------------------------

În Managerul de aplicații căutați aplicația instalată și selectați opțiunea de dezinstalare (Remove). Pentru a dezinstala VLC, dacă l-ați instalat prin APT, folosiți în terminal ``sudo apt remove vlc``. Citiți lista pachetelor care urmează să fie dezinstalate înainte de confirmare. Pentru o aplicație Flatpak, puteți folosi comanda ``flatpak uninstall ID_APLICATIE``, înlocuind ``ID_APLICATIE`` cu identificatorul afișat de ``flatpak list --app``. Pentru o aplicație AppImage, ștergeți fișierul AppImage dacă nu îl mai utilizați. Dezinstalarea nu șterge neapărat toate setările personale ale aplicației. Salvați datele importante înainte de dezinstalare.

Nu rulați scripturi de instalare necunoscute cu ``sudo``. Dacă aveți nevoie de o aplicație disponibilă numai pentru Windows, consultați articolul „:doc:`windows`”.
