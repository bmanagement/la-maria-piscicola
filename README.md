# La María Piscícola — app de gestión

- **App en producción:** `index.html` (raíz) → https://bmanagement.github.io/la-maria-piscicola/
- **Versión de prueba:** `Prueba/` → https://bmanagement.github.io/la-maria-piscicola/Prueba/

## Código fuente (desde dic 2026)
- `src/app.js` — código de la app (fuente de verdad). Se extrajo de la versión en producción porque `la_maria_piscicola.jsx` estaba desactualizado (obsoleto, no editar).
- `src/head.html` — cabecera HTML (íconos).
- `tools/build.py` — arma el `index.html`: `python3 tools/build.py <config.js> <entorno> <salida>`.

## Datos y seguridad
- Base: Firebase Realtime Database. Estructura nueva en `v2/` (un nodo por sección: tanks, inv, log, …). `appdata` = estructura antigua (un solo bloque).
- Acceso con Google. Roles en `LMP_ROLES` (src/app.js) **y** en las reglas de Firebase (`firebase/`): las reglas son las que realmente protegen los datos.
- `firebase/rules-1-prueba.json` → durante pruebas (la app actual sigue funcionando).
- `firebase/rules-2-final.json` → al salir a producción (cierra `appdata`).
