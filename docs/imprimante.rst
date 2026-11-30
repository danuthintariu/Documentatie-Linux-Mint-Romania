Imprimante și scanere
=====================

Multe imprimante moderne pot fi utilizate fără instalarea manuală a unui driver proprietar, inclusiv prin IPP. Imprimantele vechi sau dispozitivele multifuncționale pot avea nevoie de un pachet specific.

Adăugarea imprimantei
---------------------

Conectați imprimanta prin USB sau la aceeași rețea locală cu calculatorul. Porniți-o și verificați că nu afișează erori. Deschideți meniul și căutați Printers (Imprimante). Apăsați Add (Adaugă), dacă imprimanta nu apare automat. Alegeți dispozitivul identificat după model. Pentru o imprimantă de rețea, verificați și adresa IP afișată în meniul dispozitivului, dacă există.

Dacă se oferă o variantă fără driver specific (driverless/IPP Everywhere) pentru un model compatibil, încercați-o înainte de a instala pachete externe. Confirmați și deschideți proprietățile imprimantei pentru a imprima o pagină de test. Verificați formatul hârtiei și imprimanta implicită.

Scanarea
--------

Pentru un scaner sau o imprimantă multifuncțională, căutați Document Scanner (Scanare documente, cunoscut și ca Simple Scan). Selectați dispozitivul, alegeți modul de scanare, porniți scanarea și salvați rezultatul ca PDF sau imagine. Dacă aplicația lipsește, căutați ``simple-scan`` în Managerul de aplicații.

Depanare
--------

Dacă imprimanta nu apare, testați un alt cablu USB sau verificați că ambele dispozitive se află în aceeași rețea, nu pe o rețea de oaspeți izolată. În cazul în care lucrările rămân în coadă, deschideți coada și verificați dacă imprimanta este oprită, pusă pe pauză sau afișează o eroare. Nu trimiteți aceeași lucrare de multe ori.

În terminal puteți verifica starea serviciului de imprimare și imprimantele configurate::

   systemctl status cups --no-pager
   lpstat -p -d

Pentru scanere, ``scanimage -L`` poate lista dispozitivele recunoscute de SANE, dacă utilitarul este instalat. Absența unui dispozitiv din listă nu dovedește automat că este defect.

Când trebuie folosit driverul producătorului
--------------------------------------------

Din Linux Mint 21, multe dispozitive sunt detectate prin protocolul IPP, fără driver specific. Unele modele funcționează însă incomplet astfel. În cazul HP, pachetul HPLIP este disponibil în distribuție, iar utilitarul ``hplip-gui`` poate oferi informații și opțiuni suplimentare. Unele modele cer și un modul proprietar. Nu instalați drivere pentru alt model doar pentru că numele seamănă.

Dacă un driver de producător intră în conflict cu detectarea automată, ghidul Linux Mint indică pachetele ``ipp-usb`` și ``sane-airscan`` ca posibile cauze. Eliminarea lor poate afecta alte imprimante și scanere, deci nu este un pas de rutină. Verificați întâi modelul și documentația producătorului. Dacă producătorul sau un diagnostic confirmă că această metodă este necesară, creați mai întâi un instantaneu Timeshift și notați pachetele deja instalate. În terminal, comanda indicată în ghidul Linux Mint pentru eliminarea suportului respectiv este::

   sudo apt remove ipp-usb sane-airscan

Citiți lista pachetelor înainte de confirmare; dacă sunt propuse eliminări neașteptate, anulați. Instalați apoi driverul potrivit modelului, reconectați dispozitivul și testați imprimarea și scanarea. Pentru revenirea la detectarea automată, puteți reinstala pachetele care existau inițial, din Managerul de aplicații sau prin APT. Nu eliminați alte componente ale sistemului de imprimare.

Dacă este necesar un driver de la producător, alegeți numai pachetul pentru modelul exact și o versiune compatibilă cu sistemul. Pentru ajutor, notați modelul complet și tipul conexiunii, conform :doc:`depanare`.
