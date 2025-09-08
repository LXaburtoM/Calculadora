#!/usr/bin/env python3
"""
Calculadora de Álgebra - Script de inicio alternativo
Versión sin emojis para evitar problemas de encoding en Windows
"""

import sys
import os

def check_requirements():
    """Verifica que todas las dependencias estén instaladas."""
    try:
        import numpy as np
        print(f"Bien - NumPy {np.__version__} encontrado")
    except ImportError:
        print("Error: NumPy no está instalado.")
        print("Instale con: pip install numpy")
        return False
    
    try:
        import tkinter as tk
        print("Bien - Tkinter encontrado")
    except ImportError:
        print("Error: Tkinter no está disponible.")
        print("En algunas distribuciones de Linux, instale con:")
        print("sudo apt-get install python3-tk")
        return False
    
    return True

def main():
    """Función principal del programa."""
    print("=" * 60)
    print("CALCULADORA DE ALGEBRA - ELIMINACION DE GAUSS")
    print("=" * 60)
    print("Verificando dependencias...")
    
    if not check_requirements():
        print("\nNo se pueden satisfacer todas las dependencias.")
        print("Por favor, instale los paquetes requeridos antes de continuar.")
        sys.exit(1)
    
    print("\nTodas las dependencias están disponibles")
    print("Iniciando aplicación...")
    
    # Importar y ejecutar la aplicación
    try:
        import tkinter as tk
        from tkinter import messagebox
        
        # Crear ventana principal
        root = tk.Tk()
        root.title("Selección de Interfaz")
        root.geometry("450x300")
        root.resizable(False, False)
        root.configure(bg='lightgray')
        
        # Centrar ventana
        root.update_idletasks()
        x = (root.winfo_screenwidth() // 2) - (root.winfo_width() // 2)
        y = (root.winfo_screenheight() // 2) - (root.winfo_height() // 2)
        root.geometry(f"+{x}+{y}")
        
        # Variable para la elección
        choice = {'value': None}
        
        def select_choice(val):
            choice['value'] = val
            root.quit()
        
        # Contenido
        tk.Label(root, text="¿Qué interfaz desea usar?", 
                font=('Arial', 14, 'bold'), bg='lightgray').pack(pady=20)
        
        tk.Button(root, text="NUEVA: Matrices Rectangulares\n(3x2, 2x3, 4x3, etc.)", 
                 bg='red', fg='white', font=('Arial', 11, 'bold'),
                 command=lambda: select_choice('rectangulares'), height=2).pack(pady=5, padx=20, fill='x')
        
        tk.Button(root, text="GAUSS & GAUSS-JORDAN: Integrado\n(Interfaz moderna con ambos metodos)", 
                 bg='purple', fg='white', font=('Arial', 11, 'bold'),
                 command=lambda: select_choice('moderna'), height=2).pack(pady=5, padx=20, fill='x')
        
        tk.Button(root, text="Interfaz Moderna (Clasica)\n(Solo sistemas cuadrados)", 
                 bg='blue', fg='white', font=('Arial', 11, 'bold'),
                 command=lambda: select_choice('moderna'), height=2).pack(pady=5, padx=20, fill='x')
        
        tk.Button(root, text="Interfaz Clasica\n(Basica)", 
                 bg='gray', fg='white', font=('Arial', 11, 'bold'),
                 command=lambda: select_choice('clasica'), height=2).pack(pady=5, padx=20, fill='x')
        
        tk.Button(root, text="Salir", 
                 bg='darkgray', fg='white', font=('Arial', 11),
                 command=lambda: select_choice(None)).pack(pady=(10, 5))
        
        # Manejar cierre
        def on_closing():
            choice['value'] = None
            root.quit()
        
        root.protocol("WM_DELETE_WINDOW", on_closing)
        
        # Ejecutar
        print("Mostrando ventana de selección...")
        root.mainloop()
        
        # Obtener elección
        selected_choice = choice['value']
        root.destroy()
        
        if selected_choice is None:
            print("Operación cancelada por el usuario.")
            return
        elif selected_choice == 'rectangulares':
            print("Iniciando interfaz con matrices rectangulares...")
            try:
                from calculator_gui_mejorado import main as run_calc
                run_calc()
            except ImportError:
                print("Error: No se encontró 'calculator_gui_mejorado.py'.")
                sys.exit(1)
        elif selected_choice == 'moderna':
            print("Iniciando interfaz moderna...")
            try:
                from modern_calculator_gui import main as run_calc
                run_calc()
            except ImportError:
                print("Error: No se encontró 'modern_calculator_gui.py'.")
                sys.exit(1)
        elif selected_choice == 'clasica':
            print("Iniciando interfaz clásica...")
            try:
                from calculator_gui import main as run_calc
                run_calc()
            except ImportError:
                print("Error: No se encontró 'calculator_gui.py'.")
                sys.exit(1)
                
    except Exception as e:
        print(f"\nError inesperado: {e}")
        print("Tipo de error:", type(e).__name__)
        import traceback
        traceback.print_exc()
        sys.exit(1)

if __name__ == "__main__":
    main()
