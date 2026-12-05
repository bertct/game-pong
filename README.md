# Pong 2 Mòbils

Pong per a dues persones, cadascuna amb el seu mòbil. Cada pantalla mostra només la teva meitat del camp: la pilota surt per dalt de la teva pantalla i entra per dalt de la de l'altre.

Tot el joc és a `index.html` (HTML + CSS + JS). La connexió és amb [PeerJS](https://peerjs.com/) (WebRTC) i el servidor públic gratuït de PeerJS.

## Com jugar

1. Un jugador toca **CREAR PARTIDA** i tria si es juga a 3 punts (per defecte) o a 5. Li surt un codi de 4 lletres i un QR.
2. L'altre toca **UNIR-SE** i escriu el codi, o escaneja el QR amb la càmera (obre el joc amb el codi ja posat).
3. Compte enrere de 3 segons i treu qui ha creat la partida.
4. Arrossega el dit per la **franja fosca de sota el camp** ("ARROSSEGA AQUÍ"). La pala es col·loca just a sobre del dit, així el dit no la tapa mai.

**La dificultat puja:**
- Dins de cada punt, a cada cop de pala (teu o del rival) la pilota va un 6% més ràpida i les dues pales s'encongeixen un 5%, fins a una mida mínima. Quan s'acaba el punt, tot torna a l'inici.
- Durant la partida, cada punt jugat el servei surt un 5% més ràpid.

Tot es configura a dalt de tot d'`index.html`: `ACC`, `VMAX`, `PW0`, `PW_SHRINK`, `PW_MIN`, `V0`, `V0_STEP` i `V0_MAX`.

**Contra la màquina:** toca **CONTRA LA MÀQUINA** i tria el nivell (Fàcil, Normal o Difícil). La màquina juga l'altra meitat sense dibuixar-la, amb la mateixa física i els mateixos missatges que un mòbil de veritat, així que és com jugar en xarxa però sense rival ni connexió.

Els nivells es configuren a `CPU_LEVELS`, dins `index.html`: velocitat de la pala, error d'apuntat, temps de reacció i com d'esbiaixat intenta tornar la pilota. Al costat hi ha una taula amb el % de pilotes que falla cada nivell segons quants cops porta el punt.

## Com provar-ho amb dos mòbils (GitHub Pages)

WebRTC necessita HTTPS, i GitHub Pages el dona de franc.

1. Crea un repositori nou a GitHub (per exemple `game-pong`) i puja-hi `index.html`:
   ```powershell
   git init
   git add index.html README.md
   git commit -m "Pong 2 mòbils"
   git branch -M main
   git remote add origin https://github.com/EL-TEU-USUARI/game-pong.git
   git push -u origin main
   ```
2. Al repositori: **Settings → Pages → Build and deployment → Source: Deploy from a branch**, branca `main`, carpeta `/ (root)`, **Save**.
3. Al cap d'un minut el joc és a `https://EL-TEU-USUARI.github.io/game-pong/`.
4. Obre aquesta adreça als dos mòbils amb Chrome.

**Xarxa:** el més fiable és que els dos mòbils estiguin a la mateixa wifi. Amb dades mòbils normalment també funciona, però algunes operadores fan servir NAT que bloqueja la connexió directa. Si no connecta mai, caldria afegir un servidor TURN (vegeu "Pendent").

## Instal·lar-la com a app (PWA)

A Android amb Chrome, obre l'adreça del joc i:
- toca el botó **INSTAL·LAR APP** del menú (surt quan Chrome ho permet), o
- obre el menú de Chrome (⋮) → **Afegeix a la pantalla d'inici** / **Instal·la l'aplicació**.

L'app s'obre a pantalla completa i en vertical, amb la seva pròpia icona. Per jugar cal connexió (PeerJS), però obre a l'instant perquè els fitxers queden guardats al mòbil.

Fitxers de la PWA:
- `manifest.webmanifest`: nom, icones, pantalla completa i vertical.
- `sw.js`: service worker. Per als fitxers propis prova primer la xarxa, així cada `git push` es veu de seguida; les llibreries del CDN les treu de la memòria cau.
- `icons/`: icones generades amb `python tools/make_icons.py`.

Si canvies la llista de fitxers que guarda `sw.js`, puja el número de `CACHE` (`pong2m-v1` → `pong2m-v2`) perquè s'esborri la còpia antiga.

## App Android (Capacitor)

La carpeta `android/` és un projecte Android fet amb [Capacitor](https://capacitorjs.com/) que empaqueta el mateix `index.html`. El joc segueix vivint a l'arrel (per a GitHub Pages); `npm run build` el copia a `www/`, que és el que agafa Capacitor.

Què canvia a l'app respecte a la web:
- Sempre en vertical i a pantalla completa (sense barres del sistema). La pantalla no s'apaga.
- El QR porta a la web pública (`https://bertct.github.io/game-pong/`), perquè dins l'app la pàgina és a `localhost`. Es pot jugar app contra web sense problema.
- No fa servir el service worker.

### Requisits (una sola vegada)

- Node.js LTS
- JDK 21 (Gradle encara no suporta Java 25)
- Android SDK: n'hi ha prou amb les *command-line tools* a `%LOCALAPPDATA%\Android\Sdk`, o bé Android Studio
- `android/local.properties` amb la ruta de l'SDK (no es puja a git):
  ```
  sdk.dir=C:/Users/EL-TEU-USUARI/AppData/Local/Android/Sdk
  ```

### Generar l'APK

```powershell
$env:JAVA_HOME = "C:\Program Files\Eclipse Adoptium\jdk-21.0.13.10002-hotspot"
npm install
npm run apk
```

L'APK de prova queda a `android/app/build/outputs/apk/debug/app-debug.apk`.

### Instal·lar-la al mòbil

- Copia `app-debug.apk` al mòbil (cable, Drive, correu…), obre'l i accepta **instal·lar apps de fonts desconegudes** per a l'app amb què l'obres.
- O, amb el mòbil connectat per USB i la depuració USB activada:
  ```powershell
  & "$env:LOCALAPPDATA\Android\Sdk\platform-tools\adb.exe" install -r android\app\build\outputs\apk\debug\app-debug.apk
  ```

Cada cop que canviïs `index.html`, torna a fer `npm run apk`. Les icones d'Android es generen amb `python tools/make_icons.py`.

L'APK de depuració va signada amb una clau de prova. Per publicar-la a la Play Store caldrà una clau pròpia i un `.aab` (`gradlew bundleRelease`).

## Provar a l'ordinador

```powershell
python -m http.server 8765
```

Obre `http://localhost:8765` en dues finestres (no dues pestanyes de la mateixa finestra: el navegador atura l'animació de la pestanya que no es veu). Amb les fletxes ← → es mou la pala.

## Com funciona la xarxa

El camp lògic de cada meitat fa 1 d'amplada i 1,7 d'alçada, igual als dos mòbils; cada pantalla l'escala amb franges als costats o a dalt i a baix. Les velocitats es mesuren en "amplades de camp per segon", així el joc va igual en mòbils de mides diferents.

| Missatge | Quan |
|---|---|
| `hello` | Qui s'uneix té el canal obert. El creador respon amb `start`. |
| `start {target}` | Comença (o es reinicia) la partida. |
| `ball {x, vx, vy, n}` | La pilota surt per dalt. S'envia ja girada en mirall: `x → 1−x`, `vx → −vx`, `vy → −vy`. `n` és el nombre de cops de pala del punt (decideix la mida de les pales). |
| `point {a, b}` | La pilota m'ha passat per baix. S'envia el marcador sencer perquè no es desquadri. |
| `rematch` | Qui s'ha unit demana la revenja. |
| `ping` | Cada segon, només per detectar que s'ha perdut la connexió (avisa després de 5 s sense rebre res). |

Mentre la pilota és a la teva meitat, el teu mòbil en calcula tota la física. Qui perd un punt treu el següent.

## Ja inclòs (dels extres)

- La pilota accelera un 5% a cada cop de pala, fins a un màxim.
- L'angle de rebot depèn d'on toca la pala (fins a ±60°).
- Sons senzills (WebAudio) i vibració quan perds un punt.
- Pantalla completa, orientació vertical i pantalla sempre encesa (quan el navegador ho permet).

## Pendent

- Servidor TURN per a xarxes mòbils difícils.
- Publicar l'app a la Play Store (clau de signatura pròpia i `.aab`).
- Que el QR obri directament l'app si està instal·lada (App Links).
- Ara, si un mòbil passa l'app a segon pla, la partida es perd.
