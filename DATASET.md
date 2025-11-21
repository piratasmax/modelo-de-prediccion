# 📊 Dataset de Hongos

## Obtener el Dataset

El proyecto requiere el dataset "Mushrooms Dataset" de UCI. Tienes varias opciones:

### Opción 1: Descargar directamente (Recomendado)
```bash
# Crear directorio de datos si no existe
mkdir -p data/raw

# Descargar el dataset
curl -o data/raw/Mushrooms-Dataset.csv https://archive.ics.uci.edu/ml/machine-learning-databases/mushroom/agaricus-lepiota.data

# O si tienes wget
wget -O data/raw/Mushrooms-Dataset.csv https://archive.ics.uci.edu/ml/machine-learning-databases/mushroom/agaricus-lepiota.data
```

### Opción 2: Descargar desde el navegador
1. Ve a: https://archive.ics.uci.edu/ml/machine-learning-databases/mushroom/
2. Descarga `agaricus-lepiota.data`
3. Guárdalo como `data/raw/Mushrooms-Dataset.csv`

### Opción 3: Kaggle (si está disponible)
Busca "Mushroom Dataset" en Kaggle y descarga el archivo CSV.

## Formato del Dataset

El archivo debe llamarse exactamente `Mushrooms-Dataset.csv` y contener:
- **8,124 filas** de datos de hongos
- **23 columnas** con características categóricas
- **Columna 'class'** con valores 'e' (edible) y 'p' (poisonous)

## Verificación

Después de descargar, verifica que el archivo existe:
```bash
ls -la data/raw/Mushrooms-Dataset.csv
```

El archivo debería tener aproximadamente 150KB.

## Estructura de Columnas

El dataset original incluye estas columnas:
```
class,cap-diameter,cap-shape,cap-surface,cap-color,does-bruise-or-bleed,
gill-attachment,gill-color,gill-spacing,gill-color,stem-height,stem-width,
stem-root,stem-surface,stem-surface-above-ring,stem-surface-below-ring,
stem-color-above-ring,stem-color-below-ring,veil-type,veil-color,
ring-number,ring-type,spore-print-color,habitat,population
```

## Nota de Seguridad

⚠️ **IMPORTANTE:** Este dataset es solo para fines educativos. 
**NUNCA uses estos resultados para identificar hongos reales.** 
La identificación de hongos comestibles vs venenosos requiere 
conocimiento experto y puede ser mortal si es incorrecta.

---

¿Necesitas ayuda para descargar el dataset? 
El archivo debe estar disponible en las URL mencionadas arriba.