Descărcarea imaginii ISO
========================

Fișierul ISO conține sistemul Linux Mint și instalatorul. Nu este o aplicație Windows și nu trebuie dezarhivat pentru a crea stickul de instalare.

Alegeți versiunea și ediția
---------------------------

Accesați `pagina de descărcare Linux Mint <https://linuxmint.com/download.php>`_. Alegeți o versiune stabilă, aflată în perioada de suport, și ediția aleasă conform :doc:`alegere`. Dacă nu doriți să testați o versiune în dezvoltare, evitați imaginile marcate BETA.

În lista de servere de descărcare (mirrors), alegeți un server apropiat. Descărcarea directă prin HTTPS este cea mai simplă pentru începători. Dacă utilizați un client BitTorrent, folosiți fișierul torrent oferit de pagina oficială.

Salvați cele trei fișiere
-------------------------

Creați un director separat, de exemplu LinuxMint, în directorul Descărcări. Salvați în el:

* imaginea cu extensia ``.iso``;
* lista de sume de control ``sha256sum.txt``;
* semnătura digitală ``sha256sum.txt.gpg``.

Fișierele de verificare se află în directorul aceleiași versiuni de pe serverul de descărcare. Dacă browserul afișează conținutul fișierului text în loc să îl descarce, folosiți clic dreapta → Salvează legătura ca. Nu copiați și lipiți conținutul într-un fișier nou, deoarece semnătura verifică fișierul original.

Nu amestecați imaginile și listele de sume din versiuni diferite. Așteptați finalizarea descărcării înainte de verificare.

Urmați :doc:`verificare`, apoi :doc:`usb`.
