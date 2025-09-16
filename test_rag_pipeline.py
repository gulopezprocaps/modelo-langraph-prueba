#!/usr/bin/env python3
"""
Script de prueba para la RAG Pipeline Tool
------------------------------------------
Prueba básica de la herramienta RAG Pipeline Tool con directorios de ejemplo.
Requiere variables de entorno MISTRAL_API_KEY y OPENAI_API_KEY.
"""

import os
import json
import tempfile
from pathlib import Path

from src.tools.rag_pipeline_tool import RAGPipelineTool


def create_test_documents():
    """Crea documentos de prueba en un directorio temporal."""
    test_dir = Path(tempfile.mkdtemp(prefix="rag_test_"))
    
    # Crear algunos archivos de texto simulando documentos
    (test_dir / "documento1.txt").write_text(
        "Este es un documento de prueba número 1.\n"
        "Contiene información importante sobre el proyecto EPHI.\n"
        "Los datos aquí son ficticios para propósitos de testing."
    )
    
    (test_dir / "documento2.txt").write_text(
        "Documento de prueba número 2.\n"
        "Información adicional sobre metodologías de investigación.\n"
        "Datos de ejemplo para validar el pipeline RAG."
    )
    
    # Crear subdirectorio
    subdir = test_dir / "subdirectorio"
    subdir.mkdir()
    
    (subdir / "documento3.txt").write_text(
        "Documento en subdirectorio.\n"
        "Prueba de búsqueda recursiva de archivos.\n"
        "Contenido adicional para el vectorstore."
    )
    
    print(f"Directorio de prueba creado: {test_dir}")
    return str(test_dir)


def test_rag_pipeline_tool():
    """Prueba la RAG Pipeline Tool."""
    print("=== Prueba de RAG Pipeline Tool ===\n")
    
    # Verificar variables de entorno
    if not os.getenv("MISTRAL_API_KEY"):
        print("⚠️  MISTRAL_API_KEY no está configurada")
        return
    
    if not os.getenv("OPENAI_API_KEY"):
        print("⚠️  OPENAI_API_KEY no está configurada")
        return
    
    # Crear directorio de prueba
    test_directory = create_test_documents()
    
    try:
        # Instanciar la herramienta
        tool = RAGPipelineTool()
        
        print("🔧 Ejecutando RAG Pipeline Tool...")
        print(f"📁 Directorio: {test_directory}")
        
        # Ejecutar la herramienta
        result = tool._run(
            directories=[test_directory],
            max_workers=2,
            chunk_size=500,  # Chunks pequeños para prueba
            chunk_overlap=50,
            recursive=True
        )
        
        # Parsear y mostrar resultado
        result_data = json.loads(result)
        
        print("\n✅ Resultado:")
        print(json.dumps(result_data, indent=2, ensure_ascii=False))
        
        # Validar resultado
        if "directories" in result_data:
            vectorstore_path = result_data["directories"].get(test_directory)
            if vectorstore_path and Path(vectorstore_path).exists():
                print(f"\n✅ Vectorstore creado exitosamente: {vectorstore_path}")
                print(f"📊 Tamaño del archivo: {Path(vectorstore_path).stat().st_size} bytes")
            else:
                print("\n❌ Error: Vectorstore no fue creado")
        
        if "logs" in result_data:
            print(f"\n⚠️  Se encontraron {len(result_data['logs'])} logs/errores")
            for log in result_data["logs"]:
                print(f"   - {log}")
        
    except Exception as e:
        print(f"\n❌ Error durante la prueba: {e}")
        import traceback
        traceback.print_exc()
    
    finally:
        # Limpiar directorio de prueba
        import shutil
        try:
            shutil.rmtree(test_directory)
            print(f"\n🧹 Directorio de prueba eliminado: {test_directory}")
        except Exception as e:
            print(f"\n⚠️  No se pudo eliminar directorio de prueba: {e}")


def test_multiple_directories():
    """Prueba con múltiples directorios."""
    print("\n=== Prueba con múltiples directorios ===\n")
    
    # Crear dos directorios de prueba
    dir1 = create_test_documents()
    dir2 = create_test_documents()
    
    try:
        tool = RAGPipelineTool()
        
        print("🔧 Ejecutando con múltiples directorios...")
        print(f"📁 Directorios: {dir1}, {dir2}")
        
        result = tool._run(
            directories=[dir1, dir2],
            max_workers=2,
            chunk_size=300,
            chunk_overlap=30,
            recursive=True
        )
        
        result_data = json.loads(result)
        print("\n✅ Resultado múltiples directorios:")
        print(json.dumps(result_data, indent=2, ensure_ascii=False))
        
    except Exception as e:
        print(f"\n❌ Error en prueba múltiple: {e}")
    
    finally:
        # Limpiar
        import shutil
        for directory in [dir1, dir2]:
            try:
                shutil.rmtree(directory)
            except Exception:
                pass


if __name__ == "__main__":
    print("🚀 Iniciando pruebas de RAG Pipeline Tool\n")
    
    # Prueba básica
    test_rag_pipeline_tool()
    
    # Prueba con múltiples directorios
    test_multiple_directories()
    
    print("\n🏁 Pruebas completadas")
