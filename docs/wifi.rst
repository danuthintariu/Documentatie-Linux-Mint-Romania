Depanarea conexiunii Wi-Fi
==========================

Înainte de instalarea driverelor sau schimbarea setărilor, stabiliți unde se află problema: adaptorul Wi-Fi, autentificarea la rețea sau accesul la internet.

Rețeaua apare, dar nu vă puteți conecta
---------------------------------------

Verificați dacă Wi-Fi este activat în pictograma de rețea și dacă modul avion este dezactivat. Selectați rețeaua corectă și introduceți parola. Dacă parola s-a schimbat, deschideți setările conexiunilor de rețea, eliminați profilul salvat al acelei rețele (doar dacă știți parola) și conectați-vă din nou.

Testați aceeași rețea cu un telefon. Dacă nici telefonul nu funcționează, verificați routerul și serviciul de internet. Dacă telefonul funcționează, încercați conectarea Linux Mint la o altă rețea, de exemplu hotspotul telefonului.

Dacă problema apare numai pe o rețea, verificați dacă acea rețea cere autentificare suplimentară printr-o pagină web, de exemplu la hotel. Deschideți browserul și verificați dacă apare o pagină de autentificare. Pe o rețea proprie, încercați să vă apropiați de router și să testați atât banda de 2,4 GHz, cât și pe cea de 5 GHz dacă sunt disponibile. Nu dezactivați criptarea routerului pentru test.

Adaptorul nu apare
------------------

Deschideți terminalul și executați::

   nmcli device status
   rfkill list
   inxi -N

``nmcli`` listează dispozitivele gestionate de NetworkManager. ``rfkill`` indică blocările radio: dacă apare Hard blocked: yes, verificați comutatorul fizic, tasta dedicată sau setările firmware. Dacă apare numai Soft blocked: yes și doriți activarea Wi-Fi, puteți utiliza ``rfkill unblock wifi`` (cu sudo dacă este necesar).

Dacă adaptorul nu este identificat, utilizați ``lspci -nnk`` pentru adaptoare interne sau ``lsusb`` pentru un adaptor USB. Încercați acces temporar prin Ethernet sau partajarea conexiunii telefonului prin USB și verificați :doc:`drivere`. Nu instalați drivere bazându-vă doar pe numele comercial al adaptorului.

Sunteți conectat, dar paginile nu se deschid
--------------------------------------------

Verificați dacă sistemul a primit o adresă IP și o rută implicită::

   ip -br address
   ip route

Căutați o intrare ``default via`` în rezultat. Dacă există, puteți încerca un ping către adresa routerului indicată acolo, de exemplu ``ping -c 4 192.168.1.1`` (înlocuiți adresa cu cea reală). Pentru a separa o problemă de DNS de una de conectivitate, încercați ``ping -c 4 1.1.1.1`` și ``getent hosts linuxmint.com``. Dacă primul funcționează, dar rezolvarea numelui nu, este posibil să existe o problemă DNS. Unele rețele blochează ping, deci un rezultat negativ nu este o dovadă suficientă.

Dacă nu rezolvați problema, notați ce teste au reușit și ce mesaje au apărut. Nu publicați parolele sau adresele sensibile; consultați :doc:`depanare`.
