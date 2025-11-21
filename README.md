# 🍄 Predicción de Hongos - ML App

Una aplicación web para predecir si un hongo es comestible o venenoso usando Machine Learning.

## 📋 Descripción

Esta aplicación utiliza un modelo de Regresión Logística entrenado con el dataset de hongos de UCI para predecir si un hongo es comestible o venenoso basado en sus características físicas.

### Características Principales:
- ✅ **Interfaz web intuitiva** desarrollada con Streamlit
- ✅ **Modelo ML entrenado** con 14 características seleccionadas
- ✅ **Predicciones en tiempo real** con probabilidades
- ✅ **Deployable en Render** sin configuración adicional
- ✅ **Procesamiento robusto** que funciona tanto en local como en producción

## 🎯 Dataset

- **8,124 muestras** de hongos
- **23 características** categóricas originales
- **14 características seleccionadas** (correlación >= abs(0.25))
- **Clasificación binaria:** Comestible vs Venenoso

## 🚀 Instalación y Uso Local

### Prerrequisitos
- Python 3.8+
- pip o conda

### Pasos de Instalación

1. **Clonar el repositorio:**
```bash
git clone <tu-repositorio>
cd mushrooms
```

2. **Instalar dependencias:**
```bash
pip install -r requirements.txt
```

3. **Entrenar el modelo:**
```bash
python main.py
```

4. **Ejecutar la aplicación:**
```bash
streamlit run app/app.py
```

## 🌐 Deploy en Render

### Método Automático (Recomendado)

1. **Conectar repositorio:**
   - Ve a [render.com](https://render.com)
   - Conecta tu repositorio de GitHub
   - Selecciona "New Web Service"

2. **Configurar el servicio:**
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `streamlit run app/app.py --server.port $PORT --server.address 0.0.0.0`
   - **Environment:** Python 3

3. **Deploy:**
   - Click "Create Web Service"
   - Render automáticamente detectará el `Procfile` y desplegará la aplicación

### Variables de Entorno (Opcional)

En el dashboard de Render, puedes agregar estas variables si es necesario:
```
PYTHONUNBUFFERED=1
STREAMLIT_SERVER_HEADLESS=true
STREAMLIT_SERVER_PORT=$PORT
```

## 📁 Estructura del Proyecto

```
mushrooms/
├── main.py                    # Script de entrenamiento
├── app/
│   └── app.py                # Aplicación Streamlit principal
├── src/
│   ├── data_loader.py        # Cargador de datos
│   ├── train_model.py        # Entrenador del modelo
│   └── preprocessing.py      # Preprocesador de datos
├── data/
│   └── raw/
│       └── Mushrooms-Dataset.csv  # Dataset (no incluido)
├── models/
│   └── modelo_hongos.joblib  # Modelo entrenado (se genera)
├── reports/
│   └── metricas.json         # Métricas del modelo (se genera)
├── requirements.txt          # Dependencias
├── Procfile                  # Configuración para Render
├── .streamlit/
│   └── config.toml          # Configuración de Streamlit
└── README.md                # Este archivo
```

## 🔧 Solución de Problemas

### Problema: Probabilidades siempre iguales en Render

**Síntoma:** Cambias las características del formulario pero las probabilidades no cambian.

**Solución:** El proyecto ya incluye las correcciones:
- ✅ Procesamiento robusto de características (`create_features_vector`)
- ✅ Alineación correcta con el modelo entrenado
- ✅ Validación de formas de datos

### Problema: Error "Modelo no encontrado"

**Solución:** 
1. Asegúrate de que existe `data/raw/Mushrooms-Dataset.csv`
2. Ejecuta `python main.py` para entrenar el modelo
3. El botón "🚀 Entrenar Modelo Ahora" en la app entrenará automáticamente

### Problema: Error en deploy

**Solución:**
1. Verifica que el `Procfile` esté en la raíz del proyecto
2. Revisa los logs de Render para errores específicos
3. Asegúrate de que todas las dependencias estén en `requirements.txt`

## 📊 Métricas del Modelo

El modelo utiliza:
- **Regresión Logística** como algoritmo
- **Regularización L2** para evitar overfitting
- **Validación cruzada estratificada** para métricas
- **Características con alta correlación** (≥0.25) para mejor rendimiento

### Métricas típicas:
- **Accuracy:** 0.65-0.75
- **Precision:** 0.63-0.71
- **Recall:** 0.60-0.70
- **F1-Score:** 0.62-0.72

## ⚠️ Importante

**Este es un proyecto educativo. NO lo uses para identificar hongos reales en la naturaleza.**

La identificación de hongos comestibles vs venenosos requiere:
- Conocimiento experto de micología
- Análisis detallado de múltiples características
- Consulta con profesionales especializados

## 🔄 Actualizaciones del Proyecto

### Versión Actual (v2.0)
- ✅ Corregido problema de predicciones idénticas en Render
- ✅ Mejorado procesamiento de características
- ✅ Añadidas validaciones robustas
- ✅ Configuración optimizada para Render
- ✅ Logs de debugging mejorados

### Próximas mejoras
- [ ] Interfaz más intuitiva con iconos
- [ ] Validación de entrada más robusta
- [ ] Métricas adicionales del modelo
- [ ] Explicación de importancia de características

## 📞 Soporte

Si tienes problemas con el proyecto:

1. **Revisa la documentación** en este README
2. **Verifica los logs** en Render para errores específicos
3. **Prueba localmente** para aislar problemas de configuración

## 📄 Licencia

Este proyecto es educativo. Usar bajo tu propia responsabilidad.

---

**Desarrollado por MiniMax Agent** 🤖