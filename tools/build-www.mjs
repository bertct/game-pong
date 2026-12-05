// Copia el joc web (que viu a l'arrel per a GitHub Pages) a www/, la carpeta que empaqueta Capacitor.
import { cpSync, mkdirSync, rmSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const root = join(dirname(fileURLToPath(import.meta.url)), '..');
const www = join(root, 'www');
rmSync(www, { recursive: true, force: true });
mkdirSync(www);
for (const f of ['index.html', 'manifest.webmanifest', 'sw.js', 'icons']) {
  cpSync(join(root, f), join(www, f), { recursive: true });
}
console.log('www/ a punt');
