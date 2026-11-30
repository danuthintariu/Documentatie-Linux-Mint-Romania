Descărcarea imaginii ISO
========================

Fișierul ISO conține sistemul Linux Mint și instalatorul. Nu este o aplicație Windows și nu trebuie dezarhivat pentru a crea stickul de instalare.

Alegeți versiunea și ediția
---------------------------

Accesați `pagina de descărcare Linux Mint <https://linux-mint.ro/download/>`_. Alegeți o versiune stabilă, care beneficiază încă de actualizări de securitate, și ediția stabilită în :doc:`ghidul de alegere a ediției <alegere>`. Dacă nu doriți să testați o versiune în dezvoltare, evitați imaginile marcate BETA.

În lista de servere de descărcare (mirrors), alegeți un server apropiat. Descărcarea directă prin HTTPS este cea mai simplă pentru începători. Dacă utilizați un client BitTorrent, folosiți fișierul torrent oferit de pagina oficială.

Pentru Linux Mint Debian Edition, folosiți pagina oficială de descărcare indicată în :doc:`lmde`. Directorul ``stable`` de pe serverele de descărcare este destinat edițiilor standard, nu imaginilor LMDE.

Un exemplu de nume de fișier
----------------------------

``linuxmint-22.3-cinnamon-64bit.iso`` este un exemplu: 22.3 este versiunea, Cinnamon este ediția, iar ``64bit`` indică arhitectura pe 64 de biți. Numele fișierului descărcat poate fi diferit. Rețineți-l pentru verificarea imaginii. Dacă browserul afișează încă descărcarea în curs sau fișierul are o extensie temporară, descărcarea nu este completă.

Salvați cele trei fișiere
-------------------------

Creați un director separat, de exemplu LinuxMint, în directorul Descărcări. Salvați în el:

* imaginea cu extensia ``.iso``;
* lista sumelor de control SHA256 ``sha256sum.txt``;
* semnătura digitală ``sha256sum.txt.gpg``.

Fișierele de verificare se află în directorul aceleiași versiuni de pe serverul de descărcare. Dacă browserul afișează conținutul fișierului text în loc să îl descarce, reveniți la lista de fișiere, faceți clic dreapta pe legătură și alegeți opțiunea de salvare a acesteia (Save Link As). Nu copiați și lipiți conținutul într-un fișier nou, deoarece semnătura verifică fișierul original.

Dacă pagina comunității vă trimite direct la imaginea ISO și nu găsiți celelalte două fișiere, deschideți `serverul de descărcare Kernel.org <https://mirrors.kernel.org/linuxmint/stable/>`_ și deschideți directorul corespunzător versiunii Linux Mint descărcate. Descărcați lista și semnătura din acel director. Puteți folosi și lista de servere de la `Linux Mint <https://linuxmint.com/download.php>`_.

Nu amestecați imaginile ISO și listele sumelor de control din versiuni diferite. Așteptați finalizarea descărcării înainte de verificare.

Urmați articolul „:doc:`verificare`”, apoi articolul „:doc:`usb`”.
