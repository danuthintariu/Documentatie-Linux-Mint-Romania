Copii de rezervă pentru date
============================

O copie de rezervă trebuie să vă permită recuperarea datelor atunci când discul se defectează, ștergeți un fișier din greșeală sau calculatorul este pierdut. Timeshift protejează în primul rând sistemul, nu documentele personale.

Ce salvați
----------

Includeți documentele, fotografiile, proiectele, arhivele de e-mail, exporturile aplicațiilor, setările importante și cheile de recuperare. Dacă utilizați un program care păstrează date într-o bază proprie, verificați funcția sa de export. Salvați parolele și cheile într-un mediu protejat, separat de calculator.

Metoda simplă: disc extern
--------------------------

1. Conectați un disc extern suficient de mare și deschideți-l în managerul de fișiere.
2. Creați un director cu data copiei, de exemplu ``Backup-2026-11-30``.
3. Copiați directoarele importante din directorul personal în acesta. Pentru date de aplicații, închideți aplicațiile înainte de copiere sau folosiți exportul integrat.
4. Verificați că transferul s-a terminat. Deschideți câteva fișiere direct din copie și verificați dacă sunt cele așteptate.
5. Demontați în siguranță discul și păstrați-l separat.

La următoarea copie păstrați o versiune anterioară, în loc să suprascrieți imediat totul. Pentru date foarte importante, aplicați regula 3-2-1: trei copii în total, pe două tipuri de medii, dintre care una în altă locație.

Ce merită verificat înainte de reinstalare
------------------------------------------

Verificați și datele care nu apar în Documente: marcajele browserului, profilurile de e-mail, fișierele de lucru și eventualele directoare ascunse ale aplicațiilor. În managerul de fișiere, Ctrl+H arată directoarele ascunse. Nu copiați setările tuturor aplicațiilor peste un sistem nou fără să verificați compatibilitatea. Dacă folosiți Backup Tool (Instrument pentru copii de rezervă) din Linux Mint, verificați ce fișiere și directoare sunt incluse și unde se salvează arhiva. Nici lista de programe instalate, nici Timeshift nu înlocuiesc copia documentelor.

Cum recuperați un fișier
------------------------

Conectați discul de backup și căutați fișierul în ultima copie în care știți că era corect. Copiați-l într-un director separat, fără a suprascrie originalul înainte de verificare. După ce confirmați că fișierul se deschide, îl puteți muta la locul său.

Sincronizarea între dispozitive nu este suficientă dacă ștergerea sau deteriorarea unui fișier se propagă automat. Alegeți o metodă care păstrează versiuni anterioare și testați recuperarea periodic. Folosiți :doc:`timeshift` separat pentru revenirea la o stare funcțională a sistemului.
