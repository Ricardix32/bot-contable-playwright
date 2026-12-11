# bot-contable-playwright

Automatización contable (RPA) desarrollada en Python con Playwright. Este proyecto utiliza Chromium para ejecutar las interacciones con el navegador.

## REQUISITOS

- Windows con Git Bash.
- Python 3 instalado y accesible mediante `python`.
- Git.
- Acceso a Internet durante la instalación inicial de dependencias y Chromium.

## INSTALACIÓN INICIAL

Desde la raíz del repositorio:

```bash
git clone <URL_DEL_REPOSITORIO>
cd bot-contable-playwright
bash setup.sh
```

El script `setup.sh` propuesto crea `.venv` si no existe, instala las dependencias de `requirements.txt` y descarga Chromium para Playwright.

> **Importante:** `setup.sh` debe existir en el repositorio. Si todavía no lo has creado, utiliza el ejemplo de la sección siguiente.

## ARCHIVOS DE INSTALACIÓN

### requirements.txt

```txt
playwright==1.66.0
```

Añade aquí las demás dependencias directas que realmente use el proyecto. Si quieres registrar exactamente todo lo instalado en el entorno actual, puedes generar un listado con `python -m pip freeze > requirements.txt`, teniendo en cuenta que también incluirá dependencias transitivas.

### setup.sh (Git Bash en Windows)

```bash
#!/bin/bash
set -e

if [ ! -f ".venv/Scripts/python.exe" ]; then
    echo "Creando entorno virtual..."
    python -m venv .venv
fi

echo "Instalando dependencias..."
.venv/Scripts/python.exe -m pip install -r requirements.txt

echo "Instalando Chromium..."
.venv/Scripts/python.exe -m playwright install chromium

echo "Instalacion completada."
```

## ENTORNO VIRTUAL

- Crear manualmente: `python -m venv .venv`
- Activar en Git Bash: `source .venv/Scripts/activate`
- Desactivar: `deactivate`
- Verificar Python: `python --version`
- Verificar Playwright: `python -m pip show playwright`

> Si `pip` no se reconoce en PowerShell, activa el entorno o ejecuta el intérprete directamente: `./.venv/Scripts/python.exe -m pip install -r requirements.txt` (en PowerShell, `./` también puede escribirse `.\`).

## EJECUCIÓN DEL BOT

Con el entorno virtual activo:

```bash
python <ruta_al_script_principal.py>
```

O sin activarlo:

```bash
.venv/Scripts/python.exe <ruta_al_script_principal.py>
```

Reemplaza `<ruta_al_script_principal.py>` por el punto de entrada real del bot. No se ha definido uno en este README porque no se proporcionó la estructura del código.

## ACTUALIZAR DEPENDENCIAS

Si cambias `requirements.txt`, vuelve a ejecutar:

```bash
bash setup.sh
```

Si actualizas la versión de Playwright, este proceso también instalará la versión de Chromium compatible.

## GIT

Antes de publicar, agrega al `.gitignore`:

```gitignore
.venv/
__pycache__/
*.pyc
.env
```

Subir cambios por primera vez en la rama `main` (si el remoto `origin` ya está configurado):

```bash
git add .
git commit -m "Configuracion inicial del bot"
git push -u origin main
```

Para cambios posteriores:

```bash
git add .
git commit -m "Actualizacion del bot"
git push
```

## SOLUCIÓN DE PROBLEMAS

### `pip: command not found` o `pip no se reconoce`

Utiliza el Python del entorno virtual:

```bash
.venv/Scripts/python.exe -m pip install -r requirements.txt
```

### No se encuentra el navegador Chromium

```bash
.venv/Scripts/python.exe -m playwright install chromium
```

### El entorno virtual no está activo

```bash
source .venv/Scripts/activate
```

No es obligatorio activarlo si se utiliza directamente `.venv/Scripts/python.exe`.

## NOTAS

- La instalación de `playwright` mediante pip **no** descarga automáticamente Chromium.
- Chromium se instala en la caché de navegadores de Playwright del usuario, no necesariamente dentro de `.venv`.
- Este procedimiento está orientado a **Windows + Git Bash**, no a Docker ni a Linux.
- No se incluyen comandos Docker porque no se proporcionó un `Dockerfile` ni un archivo Compose para este proyecto.
