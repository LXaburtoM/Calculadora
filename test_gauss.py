#!/usr/bin/env python3
"""
Script de prueba para verificar el funcionamiento del algoritmo de eliminación de Gauss.
"""

import numpy as np
from gauss_elimination import GaussElimination

def test_basic_system():
    """Prueba un sistema básico 3x3."""
    print("=" * 60)
    print("PRUEBA: Sistema 3x3 básico")
    print("=" * 60)
    
    # Sistema: 3x + 2y - z = 1, 2x - 2y + 4z = 0, -x + 0.5y - z = 0
    matrix = np.array([
        [3, 2, -1],
        [2, -2, 4],
        [-1, 0.5, -1]
    ], dtype=float)
    
    vector = np.array([1, 0, 0], dtype=float)
    
    print("Sistema original:")
    print("3x₁ + 2x₂ - x₃ = 1")
    print("2x₁ - 2x₂ + 4x₃ = 0")
    print("-x₁ + 0.5x₂ - x₃ = 0")
    print()
    
    # Resolver
    solver = GaussElimination()
    solution, has_solution, error = solver.solve(matrix, vector)
    
    if has_solution:
        print("✓ Solución encontrada:")
        for i, val in enumerate(solution):
            print(f"x{i+1} = {val:.4f}")
        
        # Verificar
        print("\nVerificación:")
        verification = np.dot(matrix, solution)
        for i in range(len(vector)):
            error_val = abs(verification[i] - vector[i])
            print(f"Ecuación {i+1}: {verification[i]:.4f} ≈ {vector[i]:.4f} (Error: {error_val:.6f})")
    else:
        print(f"✗ Error: {error}")
    
    return has_solution

def test_singular_system():
    """Prueba un sistema singular (sin solución única)."""
    print("\n" + "=" * 60)
    print("PRUEBA: Sistema singular")
    print("=" * 60)
    
    # Sistema singular
    matrix = np.array([
        [1, 2, 3],
        [2, 4, 6],  # Fila dependiente
        [1, 1, 1]
    ], dtype=float)
    
    vector = np.array([1, 2, 1], dtype=float)
    
    print("Sistema singular:")
    print("x₁ + 2x₂ + 3x₃ = 1")
    print("2x₁ + 4x₂ + 6x₃ = 2")
    print("x₁ + x₂ + x₃ = 1")
    print()
    
    solver = GaussElimination()
    solution, has_solution, error = solver.solve(matrix, vector)
    
    if has_solution:
        print("✗ Error: Se esperaba que no tuviera solución única")
        return False
    else:
        print(f"✓ Correctamente detectado: {error}")
        return True

def test_2x2_system():
    """Prueba un sistema 2x2 simple."""
    print("\n" + "=" * 60)
    print("PRUEBA: Sistema 2x2 simple")
    print("=" * 60)
    
    # Sistema: 2x + 3y = 8, x - y = -1
    matrix = np.array([
        [2, 3],
        [1, -1]
    ], dtype=float)
    
    vector = np.array([8, -1], dtype=float)
    
    print("Sistema 2x2:")
    print("2x₁ + 3x₂ = 8")
    print("x₁ - x₂ = -1")
    print()
    
    solver = GaussElimination()
    solution, has_solution, error = solver.solve(matrix, vector)
    
    if has_solution:
        print("✓ Solución encontrada:")
        for i, val in enumerate(solution):
            print(f"x{i+1} = {val:.4f}")
        
        # Verificar (solución esperada: x₁ = 1, x₂ = 2)
        expected = np.array([1, 2])
        if np.allclose(solution, expected, atol=1e-4):
            print("✓ Solución correcta!")
            return True
        else:
            print("✗ Solución incorrecta")
            return False
    else:
        print(f"✗ Error inesperado: {error}")
        return False

def main():
    """Ejecuta todas las pruebas."""
    print("EJECUTANDO PRUEBAS DEL ALGORITMO DE GAUSS\n")
    
    tests_passed = 0
    total_tests = 3
    
    # Ejecutar pruebas
    if test_basic_system():
        tests_passed += 1
    
    if test_singular_system():
        tests_passed += 1
        
    if test_2x2_system():
        tests_passed += 1
    
    # Resumen
    print("\n" + "=" * 60)
    print("RESUMEN DE PRUEBAS")
    print("=" * 60)
    print(f"Pruebas pasadas: {tests_passed}/{total_tests}")
    
    if tests_passed == total_tests:
        print("✓ Todas las pruebas pasaron correctamente!")
        print("El algoritmo de eliminación de Gauss funciona correctamente.")
    else:
        print("✗ Algunas pruebas fallaron.")
        print("Revise la implementación del algoritmo.")
    
    return tests_passed == total_tests

if __name__ == "__main__":
    main()
