#!/bin/bash

set -e

echo "Instalando dependencias de Python..."
python -m pip install -r requirements.txt

echo "Instalando Chromium..."
python -m playwright install chromium

echo "Instalacion completada."