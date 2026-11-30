Actualizarea sistemului
=======================

Actualizările obișnuite corectează probleme de securitate și stabilitate și pot aduce versiuni noi ale aplicațiilor. Nu trebuie confundate cu trecerea la altă versiune Linux Mint, explicată în :doc:`upgrade`.

Folosirea Managerului de actualizări
------------------------------------

1. Deschideți Managerul de actualizări din meniu sau din pictograma de notificare a panoului.
2. Apăsați Refresh (Reîmprospătează) pentru a obține lista disponibilă.
3. Examinați actualizările propuse. Dacă managerul însuși trebuie actualizat mai întâi, aplicați actualizarea oferită și reîmprospătați lista.
4. Apăsați Install Updates (Instalează actualizările), introduceți parola și așteptați finalizarea. Mențineți conexiunea la internet și alimentarea.
5. Reporniți dacă sistemul solicită acest lucru sau dacă doriți să utilizați un nucleu nou instalat.

Configurați în prealabil :doc:`timeshift`, mai ales înainte de actualizări importante. Actualizările de securitate merită aplicate regulat, chiar dacă sistemul funcționează aparent fără probleme.

Ce actualizați și când reporniți
--------------------------------

Actualizările de securitate repară vulnerabilități, cele ale aplicațiilor pot corecta erori și cele ale nucleului (kernel) pot îmbunătăți securitatea și compatibilitatea hardware. Nucleul este componenta care comunică între sistem și hardware. Echipa Linux Mint recomandă aplicarea actualizărilor disponibile împreună cu instantanee de sistem configurate.

Un nucleu nou se instalează de obicei alături de cel vechi. Veți folosi noua versiune după repornire. Dacă un driver nu mai funcționează, puteți selecta un nucleu anterior din meniul GRUB. Pentru a vedea nucleul utilizat în prezent, deschideți Terminal din meniu și executați ``uname -r``. Nu instalați o serie mai nouă de nucleu la întâmplare. Pentru drivere suplimentare care folosesc DKMS, ``dkms status`` poate arăta dacă modulul este instalat pentru nucleul respectiv.

În preferințele Managerului de actualizări puteți configura verificarea sau instalarea automată, dacă versiunea o permite. Păstrați instantanee și verificați periodic dacă actualizările s-au instalat.

Actualizările din terminal
--------------------------

Interfața grafică este suficientă pentru majoritatea utilizatorilor. Dacă preferați terminalul, pentru pachetele APT puteți folosi::

   sudo apt update
   sudo apt upgrade

Prima comandă actualizează catalogul pachetelor, nu aplicațiile. A doua afișează lista pachetelor care vor fi actualizate. Citiți lista înainte de confirmare. La introducerea parolei pentru sudo nu apar caractere pe ecran; este normal.

Pentru aplicațiile Flatpak instalate, actualizarea se poate face separat cu ``flatpak update``. Unele versiuni ale Managerului de actualizări integrează și aceste actualizări.

Dacă preferați instrumentul specific Linux Mint, comanda ``mintupdate-cli list`` listează actualizările, iar ``mintupdate-cli -h`` explică opțiunile. Pentru începători, interfața grafică rămâne metoda recomandată.

Dacă o actualizare nu reușește
------------------------------

Verificați conexiunea la internet și spațiul disponibil cu ``df -h``. Dacă un alt manager de pachete este deschis, închideți-l după finalizarea operațiunii și încercați din nou. Nu ștergeți manual fișierele de blocare APT și nu opriți procesele care instalează pachete.

Pentru probleme apărute după un nucleu nou, reporniți și selectați un nucleu anterior din Advanced options for Linux Mint, dacă este încă instalat. În Managerul de actualizări, View → Linux Kernels (Vizualizare → Nuclee Linux) permite gestionarea nucleelor. Nu eliminați nucleul aflat în utilizare și păstrați o versiune funcțională. Dacă problema persistă, folosiți :doc:`timeshift` sau :doc:`depanare`.
