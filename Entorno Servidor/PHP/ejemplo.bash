#!/bin/bash

# Carpeta donde están los archivos (por defecto la actual)
DIRECTORIO="."

# Prefijo para el nuevo nombre
PREFIJO="archivo"

# Fecha actual en formato YYYY-MM-DD
FECHA=$(date +"%Y-%m-%d")

# Contador
i=1

# Recorremos todos los archivos en el directorio
for archivo in "$DIRECTORIO"/*; do
    if [ -f "$archivo" ]; then
        # Extraer extensión del archivo
        extension="${archivo##*.}"

        # Generar nuevo nombre con fecha
        nuevo_nombre="${DIRECTORIO}/${PREFIJO}_${i}_${FECHA}.${extension}"

        # Renombrar
        mv "$archivo" "$nuevo_nombre"
        echo "Renombrado: $archivo -> $nuevo_nombre"

        # Incrementar contador
        ((i++))
    fi
done
