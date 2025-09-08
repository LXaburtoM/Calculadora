"""
Calculadora de Álgebra - Resolución de Sistemas de Ecuaciones Lineales
Método de Eliminación de Gauss

Autor: Asistente AI
Fecha: 2025
Descripción: Programa para resolver sistemas de ecuaciones lineales usando el método
            de eliminación de Gauss con interfaz gráfica intuitiva.

Requisitos:
- Python 3.7+
- numpy
- tkinter (incluido por defecto en Python)

Uso: python main.py
"""

import sys
import os

def check_requirements():
    """Verifica que todas las dependencias estén instaladas."""
    try:
        import numpy as np
        print(f"✓ NumPy {np.__version__} encontrado")
    except ImportError:
        print("✗ Error: NumPy no está instalado.")
        print("Instale con: pip install numpy")
        return False
    
    try:
        import tkinter as tk
        print("✓ Tkinter encontrado")
    except ImportError:
        print("✗ Error: Tkinter no está disponible.")
        print("En algunas distribuciones de Linux, instale con:")
        print("sudo apt-get install python3-tk")
        return False
    
    return True

def main():
    """Función principal del programa."""
    print("=" * 60)
    print("CALCULADORA DE ÁLGEBRA - ELIMINACIÓN DE GAUSS")
    print("=" * 60)
    print("Verificando dependencias...")
    
    if not check_requirements():
        print("\nNo se pueden satisfacer todas las dependencias.")
        print("Por favor, instale los paquetes requeridos antes de continuar.")
        sys.exit(1)
    
    print("\n✓ Todas las dependencias están disponibles")
    print("Iniciando aplicación...")
    
    # Importar y ejecutar la aplicación
    try:
        # Preguntar qué versión usar
        import tkinter as tk
        from tkinter import messagebox
        
        root = tk.Tk()
        root.withdraw()  # Ocultar ventana principal
        
        choice = messagebox.askyesnocancel(
            "Selección de Interfaz",
            "¿Qué interfaz desea usar?\n\n" +
            "• SÍ: Interfaz Moderna (Recomendada)\n" +
            "• NO: Interfaz Clásica\n" +
            "• Cancelar: Salir"
        )
        
        root.destroy()
        
        if choice is None:  # Cancelar
            print("Operación cancelada por el usuario.")
            return
        elif choice:  # Interfaz Moderna
            print("Iniciando interfaz moderna...")
            from modern_calculator_gui import main as run_modern_calculator
            run_modern_calculator()
        else:  # Interfaz Clásica
            print("Iniciando interfaz clásica...")
            from calculator_gui import main as run_calculator
            run_calculator()
    except ImportError as e:
        print(f"\n✗ Error al importar módulos: {e}")
        print("Asegúrese de que todos los archivos estén en el directorio correcto:")
        print("- main.py")
        print("- calculator_gui.py") 
        print("- gauss_elimination.py")
        sys.exit(1)
    except Exception as e:
        print(f"\n✗ Error inesperado: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
