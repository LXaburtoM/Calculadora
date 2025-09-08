import numpy as np
from typing import Tuple, List, Optional

class GaussJordan:
    """
    Clase para resolver sistemas de ecuaciones lineales usando eliminación de Gauss-Jordan.
    Reduce la matriz aumentada a la forma escalonada reducida (matriz identidad).
    """
    
    def __init__(self):
        self.steps = []  # Almacena los pasos de la eliminación
        self.operations = []  # Almacena las operaciones realizadas
    
    def solve(self, matrix: np.ndarray, vector: np.ndarray) -> Tuple[Optional[np.ndarray], bool, str]:
        """
        Resuelve el sistema de ecuaciones Ax = b usando eliminación de Gauss-Jordan.
        
        Args:
            matrix: Matriz de coeficientes A (n x n)
            vector: Vector independiente b (n x 1)
            
        Returns:
            Tuple con:
            - Solución del sistema (None si no tiene solución única)
            - Boolean indicando si tiene solución única
            - Mensaje de error si aplica
        """
        try:
            # Reiniciar pasos y operaciones
            self.steps = []
            self.operations = []
            
            # Verificar que sea matriz cuadrada
            n = len(matrix)
            if matrix.shape != (n, n):
                return None, False, "Gauss-Jordan requiere matriz cuadrada"
            
            # Crear matriz aumentada
            augmented = np.column_stack((matrix.astype(float), vector.astype(float)))
            
            # Guardar matriz inicial
            self.steps.append(augmented.copy())
            self.operations.append("Matriz aumentada inicial:")
            
            # FASE 1: Eliminación hacia adelante (forma triangular superior)
            for i in range(n):
                # Buscar pivote
                pivot_row = self._find_pivot(augmented, i)
                
                if pivot_row == -1:
                    return None, False, "Sistema sin solución única (matriz singular)"
                
                # Intercambiar filas si es necesario
                if pivot_row != i:
                    augmented[[i, pivot_row]] = augmented[[pivot_row, i]]
                    self.steps.append(augmented.copy())
                    self.operations.append(f"Intercambiar fila {i+1} con fila {pivot_row+1}")
                
                # Verificar si el pivote es cero
                if abs(augmented[i, i]) < 1e-10:
                    return None, False, "Sistema sin solución única (pivote nulo)"
                
                # Hacer que el pivote sea 1
                if abs(augmented[i, i] - 1.0) > 1e-10:
                    divisor = augmented[i, i]
                    augmented[i] = augmented[i] / divisor
                    self.steps.append(augmented.copy())
                    self.operations.append(f"F{i+1} = F{i+1} / {divisor:.2f} (hacer pivote = 1)")
                
                # Eliminar elementos debajo del pivote
                for j in range(i + 1, n):
                    if abs(augmented[j, i]) > 1e-10:
                        factor = augmented[j, i]
                        augmented[j] = augmented[j] - factor * augmented[i]
                        
                        self.steps.append(augmented.copy())
                        self.operations.append(f"F{j+1} = F{j+1} - ({factor:.2f}) * F{i+1}")
            
            # FASE 2: Eliminación hacia atrás (formar matriz identidad)
            for i in range(n - 1, -1, -1):
                # Eliminar elementos arriba del pivote
                for j in range(i):
                    if abs(augmented[j, i]) > 1e-10:
                        factor = augmented[j, i]
                        augmented[j] = augmented[j] - factor * augmented[i]
                        
                        self.steps.append(augmented.copy())
                        self.operations.append(f"F{j+1} = F{j+1} - ({factor:.2f}) * F{i+1}")
            
            # La solución está directamente en la última columna
            solution = augmented[:, n]
            
            return solution, True, ""
            
        except Exception as e:
            return None, False, f"Error en el cálculo: {str(e)}"
    
    def _find_pivot(self, matrix: np.ndarray, col: int) -> int:
        """
        Encuentra la fila con el mayor elemento en valor absoluto para usar como pivote.
        
        Args:
            matrix: Matriz aumentada
            col: Columna donde buscar el pivote
            
        Returns:
            Índice de la fila con el mayor pivote, -1 si todos son cero
        """
        n = len(matrix)
        max_val = 0
        pivot_row = -1
        
        for i in range(col, n):
            if abs(matrix[i, col]) > max_val:
                max_val = abs(matrix[i, col])
                pivot_row = i
        
        return pivot_row if max_val > 1e-10 else -1
    
    def get_steps(self) -> List[Tuple[np.ndarray, str]]:
        """
        Retorna los pasos del proceso de eliminación.
        
        Returns:
            Lista de tuplas (matriz, operación)
        """
        return list(zip(self.steps, self.operations))
    
    def format_matrix(self, matrix: np.ndarray, decimals: int = 2) -> str:
        """
        Formatea una matriz para mostrarla de manera legible.
        
        Args:
            matrix: Matriz a formatear
            decimals: Número de decimales a mostrar
            
        Returns:
            String con la matriz formateada
        """
        rows = []
        for row in matrix:
            formatted_row = []
            for val in row[:-1]:  # Coeficientes
                formatted_row.append(f"{val:8.{decimals}f}")
            formatted_row.append("  |")
            formatted_row.append(f"{row[-1]:8.{decimals}f}")  # Término independiente
            rows.append(" ".join(formatted_row))
        
        return "\n".join(rows)
    
    def is_identity_matrix(self, matrix: np.ndarray, tolerance: float = 1e-10) -> bool:
        """
        Verifica si la parte izquierda de la matriz aumentada es una matriz identidad.
        
        Args:
            matrix: Matriz aumentada
            tolerance: Tolerancia para comparación numérica
            
        Returns:
            True si es matriz identidad, False en caso contrario
        """
        n = len(matrix)
        identity_part = matrix[:, :n]  # Solo la parte de coeficientes
        
        # Crear matriz identidad esperada
        expected_identity = np.eye(n)
        
        # Comparar con tolerancia
        return np.allclose(identity_part, expected_identity, atol=tolerance)
    
    def get_solution_directly(self) -> Optional[np.ndarray]:
        """
        Obtiene la solución directamente de la matriz identidad (última columna).
        
        Returns:
            Vector solución si la matriz está en forma reducida, None en caso contrario
        """
        if not self.steps:
            return None
        
        final_matrix = self.steps[-1]
        
        if self.is_identity_matrix(final_matrix):
            n = len(final_matrix)
            return final_matrix[:, n]  # Última columna = solución
        
        return None
