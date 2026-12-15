# Among Us para PS5 (homebrew)

Ejecuta el juego **Android** Among Us en una PS5 con homebrew, con tu propia copia del juego (APK o
XAPK arm64). Esta app **no incluye Among Us**: tú pones el archivo.

*English below.*

## Instalación

1. Instala la app desde **Prospero Store** (o descomprime `PPSA75866.zip` en `/data/homebrew/` y
   regístrala con ShadowMountPlus).
2. Consigue el XAPK (o APK) de Among Us para Android, versión **arm64**. Probado con
   **Among Us 2026.11.3**.
3. Copia el archivo dentro de la carpeta `game/` de la app, por ejemplo
   **`/data/homebrew/PPSA75866/game/`**, por FTP o con PS5 Upload. El nombre del archivo da igual.
4. Abre la app.

## Límites conocidos

- Funciona, pero a veces baja el rendimiento.
- La primera vez que abres el juego tarda más: el código ARM se traduce para el procesador de la PS5.
- Al actualizar la app, Prospero Store reemplaza su carpeta: vuelve a copiar el archivo del juego en
  `game/`. Los datos del juego (sesión, ajustes) también se guardan dentro de la carpeta de la app.
- No es un cliente oficial. Usarlo puede ir contra las condiciones de uso de Innersloth: tú decides si
  lo usas con tu cuenta.

## Cómo está hecho

Es el motor **[Hydroid](https://github.com/ZiZc3/Hydroid)** de AZiZ (GPL-3.0), que ejecuta juegos
Android en la PS5, tal cual está en su repositorio, con dos cambios pequeños para Among Us (en
`patches/`, ya aplicados al código de `src/`):

- `10_eos.py`: la parte Java de Epic Online Services (el inicio de sesión en línea de Among Us) y las
  propiedades del sistema Android que leen Unity y EOS.
- `20_enum_fields.py`: las constantes de tipo enum de Java devuelven un objeto, no null (EOS se negaba
  a iniciar).

Compilación: [BUILD.md](BUILD.md) de Hydroid, con `ANGLE=0`. Para armar el zip de la app,
`tools/make_release.sh`. El README original de Hydroid está en [HYDROID.md](HYDROID.md).

Among Us es una marca de Innersloth. Este proyecto no está afiliado a Innersloth ni a Sony, y no
contiene archivos de Among Us ni de Sony.

Licencia: GPL-3.0 ([LICENSE](LICENSE)).

---

# Among Us for PS5 (homebrew)

Runs the **Android** game Among Us on a PS5 with homebrew, from your own copy of the game (arm64 APK or
XAPK). Among Us is **not included**.

1. Install the app from **Prospero Store** (or unzip `PPSA75866.zip` into `/data/homebrew/` and register
   it with ShadowMountPlus).
2. Get the **arm64** Among Us XAPK (or APK) for Android. Tested with **2026.11.3**.
3. Copy it into the app's `game/` folder, for example **`/data/homebrew/PPSA75866/game/`** (any file
   name).
4. Start the app.

It works, with some performance drops at times. First start is slower (ARM code is translated). When
the app updates, Prospero Store replaces its folder: copy the game file into `game/` again. The game's
data is kept inside the app's folder too. This is not an official client; using it may break
Innersloth's terms of use.

Built on **[Hydroid](https://github.com/ZiZc3/Hydroid)** by AZiZ (GPL-3.0), unchanged except for two
small patches for Among Us in `patches/` (already applied to `src/`): Epic Online Services' Java side
for online sign-in, and non-null Java enum constants so EOS starts.

Among Us is a trademark of Innersloth. This project is not affiliated with Innersloth or Sony and
contains no Among Us or Sony files. License: GPL-3.0.
