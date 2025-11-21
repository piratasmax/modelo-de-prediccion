#!/usr/bin/env python3
"""
Script de configuración automática para el proyecto de hongos
Instala dependencias, descarga el dataset y entrena el modelo inicial
"""

import os
import sys
import subprocess
import urllib.request

def run_command(command, description):
    """Ejecuta un comando y maneja errores"""
    print(f"🔄 {description}...")
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True)
        print(f"✅ {description} completado")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Error en {description}: {e}")
        print(f"Salida: {e.stdout.decode()}")
        print(f"Error: {e.stderr.decode()}")
        return False

def download_dataset():
    """Descarga el dataset de hongos"""
    data_dir = "data/raw"
    dataset_file = "data/raw/Mushrooms-Dataset.csv"
    dataset_url = "https://archive.ics.uci.edu/ml/machine-learning-databases/mushroom/agaricus-lepiota.data"
    
    # Crear directorio si no existe
    os.makedirs(data_dir, exist_ok=True)
    
    # Verificar si el archivo ya existe
    if os.path.exists(dataset_file):
        print(f"✅ Dataset ya existe en {dataset_file}")
        return True
    
    print(f"📥 Descargando dataset desde {dataset_url}...")
    try:
        urllib.request.urlretrieve(dataset_url, dataset_file)
        print(f"✅ Dataset descargado exitosamente en {dataset_file}")
        return True
    except Exception as e:
        print(f"❌ Error descargando dataset: {e}")
        print(f"💡 Puedes descargar manualmente desde: {dataset_url}")
        print(f"💡 Y guardarlo como: {dataset_file}")
        return False

def main():
    """Función principal de configuración"""
    print("🍄 CONFIGURACIÓN AUTOMÁTICA - PROYECTO HONGOS")
    print("=" * 50)
    
    success_steps = 0
    total_steps = 4
    
    # Paso 1: Verificar Python
    print(f"\n1️⃣ Verificando Python...")
    python_version = sys.version_info
    if python_version.major >= 3 and python_version.minor >= 8:
        print(f"✅ Python {python_version.major}.{python_version.minor} OK")
        success_steps += 1
    else:
        print(f"❌ Python 3.8+ requerido. Versión actual: {python_version.major}.{python_version.minor}")
        print("💡 Actualiza Python y vuelve a ejecutar este script")
        return
    
    # Paso 2: Instalar dependencias
    print(f"\n2️⃣ Instalando dependencias...")
    if run_command("pip install -r requirements.txt", "Instalación de dependencias"):
        success_steps += 1
    else:
        print("❌ Error instalando dependencias. Instala manualmente:")
        print("   pip install streamlit pandas scikit-learn joblib numpy")
        return
    
    # Paso 3: Descargar dataset
    print(f"\n3️⃣ Configurando dataset...")
    if download_dataset():
        success_steps += 1
    
    # Paso 4: Entrenar modelo inicial
    print(f"\n4️⃣ Entrenando modelo inicial...")
    if run_command("python main.py", "Entrenamiento del modelo"):
        success_steps += 1
    
    # Resumen final
    print("\n" + "=" * 50)
    print("📋 RESUMEN DE CONFIGURACIÓN")
    print("=" * 50)
    
    print(f"✅ Pasos completados: {success_steps}/{total_steps}")
    
    if success_steps == total_steps:
        print("\n🎉 ¡CONFIGURACIÓN COMPLETADA!")
        print("\n🚀 Para ejecutar la aplicación:")
        print("   streamlit run app/app.py")
        print("\n🌐 Para deployar en Render:")
        print("   1. Sube este proyecto a GitHub")
        print("   2. Conecta con Render")
        print("   3. Render detectará automáticamente el Procfile")
    else:
        print("\n⚠️  CONFIGURACIÓN INCOMPLETA")
        print("💡 Completa los pasos faltantes manualmente")
    
    print("\n📚 Documentación completa en README.md")

if __name__ == "__main__":
    main()