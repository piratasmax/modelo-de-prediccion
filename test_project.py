#!/usr/bin/env python3
"""
Script de prueba para verificar que el proyecto funciona correctamente
"""

import os
import sys
import pandas as pd
import joblib
import json

def test_imports():
    """Prueba que todas las importaciones funcionan"""
    print("🔍 Probando importaciones...")
    try:
        import streamlit
        import pandas as pd
        import sklearn
        import joblib
        print("✅ Todas las dependencias disponibles")
        return True
    except ImportError as e:
        print(f"❌ Error de importación: {e}")
        print("💡 Ejecuta: pip install -r requirements.txt")
        return False

def test_files():
    """Prueba que los archivos del proyecto existen"""
    print("\n🔍 Verificando estructura de archivos...")
    required_files = [
        "main.py",
        "app/app.py",
        "src/data_loader.py",
        "src/train_model.py",
        "src/preprocessing.py",
        "requirements.txt",
        "Procfile"
    ]
    
    missing_files = []
    for file_path in required_files:
        if os.path.exists(file_path):
            print(f"✅ {file_path}")
        else:
            print(f"❌ {file_path}")
            missing_files.append(file_path)
    
    return len(missing_files) == 0

def test_data():
    """Prueba que el dataset existe y es válido"""
    print("\n🔍 Verificando dataset...")
    dataset_path = "data/raw/Mushrooms-Dataset.csv"
    
    if not os.path.exists(dataset_path):
        print(f"❌ Dataset no encontrado: {dataset_path}")
        print("💡 Ejecuta: python setup.py o descarga manualmente")
        return False
    
    try:
        df = pd.read_csv(dataset_path)
        print(f"✅ Dataset válido: {df.shape[0]} filas, {df.shape[1]} columnas")
        
        # Verificar columnas esperadas
        if 'class' in df.columns:
            print("✅ Columna 'class' encontrada")
            print(f"✅ Distribución de clases: {df['class'].value_counts().to_dict()}")
        else:
            print("⚠️  Columna 'class' no encontrada")
        
        return True
    except Exception as e:
        print(f"❌ Error leyendo dataset: {e}")
        return False

def test_model():
    """Prueba que el modelo entrenado existe y es válido"""
    print("\n🔍 Verificando modelo...")
    model_path = "models/modelo_hongos.joblib"
    
    if not os.path.exists(model_path):
        print(f"❌ Modelo no encontrado: {model_path}")
        print("💡 Ejecuta: python main.py para entrenar el modelo")
        return False
    
    try:
        model = joblib.load(model_path)
        print(f"✅ Modelo cargado: {type(model).__name__}")
        print(f"✅ Características del modelo: {len(model.feature_names_in_)}")
        
        # Verificar métricas
        metrics_path = "reports/metricas.json"
        if os.path.exists(metrics_path):
            with open(metrics_path, 'r') as f:
                metrics = json.load(f)
            print(f"✅ Métricas disponibles: {list(metrics.keys())}")
        else:
            print("⚠️  Métricas no encontradas")
        
        return True
    except Exception as e:
        print(f"❌ Error con el modelo: {e}")
        return False

def test_functionality():
    """Prueba funcionalidad básica"""
    print("\n🔍 Probando funcionalidad básica...")
    
    # Probar carga de datos
    try:
        from src.data_loader import DataLoader
        from src.preprocessing import Preprocesador
        
        if os.path.exists("data/raw/Mushrooms-Dataset.csv"):
            loader = DataLoader("data/raw/Mushrooms-Dataset.csv")
            df = loader.cargar_datos()
            
            preprocessor = Preprocesador()
            X, y = preprocessor.preparar_datos(df)
            
            print(f"✅ Procesamiento exitoso: {X.shape[1]} características, {len(y)} muestras")
            return True
        else:
            print("❌ No se puede probar sin dataset")
            return False
            
    except Exception as e:
        print(f"❌ Error en funcionalidad: {e}")
        return False

def main():
    """Función principal de testing"""
    print("🧪 SCRIPT DE PRUEBA - PROYECTO HONGOS")
    print("=" * 50)
    
    tests = [
        ("Importaciones", test_imports),
        ("Estructura de archivos", test_files),
        ("Dataset", test_data),
        ("Modelo entrenado", test_model),
        ("Funcionalidad básica", test_functionality)
    ]
    
    passed_tests = 0
    total_tests = len(tests)
    
    for test_name, test_func in tests:
        try:
            if test_func():
                passed_tests += 1
            else:
                print(f"⚠️  {test_name}: FALLÓ")
        except Exception as e:
            print(f"❌ {test_name}: ERROR - {e}")
    
    # Resumen final
    print("\n" + "=" * 50)
    print("📋 RESUMEN DE PRUEBAS")
    print("=" * 50)
    print(f"✅ Pruebas pasadas: {passed_tests}/{total_tests}")
    
    if passed_tests == total_tests:
        print("\n🎉 ¡TODAS LAS PRUEBAS PASARON!")
        print("\n🚀 Tu proyecto está listo para usar:")
        print("   streamlit run app/app.py")
        print("\n🌐 O deployar en Render")
    elif passed_tests >= total_tests - 1:
        print("\n⚠️  Proyecto casi listo (una prueba menor falló)")
        print("💡 Puedes continuar con el desarrollo")
    else:
        print("\n❌ Proyecto necesita configuración")
        print("💡 Ejecuta: python setup.py")
    
    return passed_tests == total_tests

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)