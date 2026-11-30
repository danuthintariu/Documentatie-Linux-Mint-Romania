Actualizarea sistemului
=======================

Actualizările obișnuite corectează probleme de securitate și stabilitate și pot aduce versiuni noi ale aplicațiilor. Nu trebuie confundate cu trecerea la o altă versiune de Linux Mint, explicată în :doc:`ghidul de trecere la o versiune nouă <upgrade>`.

Utilizarea Administratorului de actualizări
-------------------------------------------

1. Deschideți **Administrator de actualizări** (Update Manager) din meniu sau printr-un clic pe pictograma acestuia din zona de notificări.
2. Apăsați Reîncarcă (Refresh) pentru a obține lista actualizărilor disponibile.
3. Examinați actualizările propuse. Dacă Administratorul de actualizări trebuie actualizat mai întâi, aplicați actualizarea oferită și reîmprospătați lista.
4. Apăsați Instalează actualizările (Install Updates), introduceți parola și așteptați finalizarea. Nu întrerupeți conexiunea la internet și nu opriți calculatorul în timpul instalării.
5. Reporniți dacă sistemul solicită acest lucru sau dacă doriți să utilizați un nucleu nou instalat.

Configurați în prealabil :doc:`Timeshift <timeshift>` pentru a putea restaura sistemul, mai ales înainte de actualizări importante. Aplicați regulat actualizările de securitate, chiar dacă sistemul funcționează aparent fără probleme.

Tipuri de actualizări și repornirea sistemului
----------------------------------------------

Actualizările de securitate remediază vulnerabilități. Cele ale aplicațiilor pot corecta erori, iar actualizările nucleului (kernel) pot îmbunătăți securitatea și compatibilitatea hardware. Nucleul este componenta centrală a sistemului de operare, care gestionează memoria, procesele și accesul la componentele hardware. Echipa Linux Mint recomandă instalarea actualizărilor disponibile și configurarea instantaneelor de sistem cu Timeshift.

Un nucleu nou se instalează de obicei alături de cel vechi. Veți folosi noua versiune după repornire. Dacă un driver nu mai funcționează, puteți selecta un nucleu anterior din meniul GRUB, programul de pornire care permite alegerea sistemului sau a nucleului. Pentru a vedea nucleul utilizat în prezent, deschideți Terminal din meniu și executați ``uname -r``. Nu treceți la o altă serie a nucleului fără un motiv clar. Pentru drivere suplimentare care folosesc DKMS (mecanismul de reconstruire a modulelor pentru un nucleu nou), ``dkms status`` poate arăta dacă modulul este instalat pentru nucleul respectiv.

În preferințele Administratorului de actualizări puteți configura verificarea sau instalarea automată, dacă versiunea o permite. Păstrați instantanee și verificați periodic dacă actualizările s-au instalat.

Actualizările din terminal
--------------------------

Interfața grafică este suficientă pentru majoritatea utilizatorilor. Dacă preferați terminalul, pentru pachetele de sistem gestionate prin APT puteți folosi::

   sudo apt update
   sudo apt upgrade

Prima comandă actualizează lista pachetelor disponibile în depozite, nu aplicațiile. A doua afișează lista pachetelor care vor fi actualizate. Citiți lista înainte de confirmare. La introducerea parolei pentru sudo nu apar caractere pe ecran; este normal.

Pentru aplicațiile Flatpak instalate, actualizarea se poate face separat cu ``flatpak update``. Unele versiuni ale Administratorului de actualizări integrează și aceste actualizări.

Dacă preferați instrumentul specific Linux Mint, comanda ``mintupdate-cli list`` listează actualizările, iar ``mintupdate-cli -h`` explică opțiunile. Pentru începători, interfața grafică rămâne metoda recomandată.

Dacă o actualizare nu reușește
------------------------------

Verificați conexiunea la internet și spațiul disponibil cu ``df -h``. Dacă un alt manager de pachete este deschis, închideți-l după finalizarea operațiunii și încercați din nou. Nu ștergeți manual fișierele de blocare APT și nu opriți procesele care instalează pachete.

Dacă apar probleme după instalarea unui nucleu nou, reporniți și selectați un nucleu anterior din Opțiuni avansate pentru Linux Mint (Advanced options for Linux Mint), dacă este încă instalat. În Administratorul de actualizări, Vizualizare → Nuclee Linux (View → Linux Kernels) permite gestionarea nucleelor. Nu dezinstalați nucleul aflat în utilizare și păstrați o versiune funcțională. Dacă problema persistă, folosiți :doc:`Timeshift <timeshift>` sau consultați articolul „:doc:`depanare`”.
