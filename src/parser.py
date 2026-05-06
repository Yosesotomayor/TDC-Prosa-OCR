import re

class ConfigParser:
    @staticmethod
    def parse_row(row_texts):
        # Intentamos encontrar un patrón de fila de datos
        # Típicamente: [ID, Nombre..., Inicio, Fin, Longitud, Tipo, R/O, ...]
        # O: [ID, Nombre..., Inicio, -, Fin, Longitud, Tipo, R/O, ...]
        
        if not row_texts or not re.match(r'^\d+$', row_texts[0]):
            return None

        # Buscamos los números que parecen posiciones
        # Queremos encontrar dos números seguidos (o separados por '-') que representen el rango
        nums = []
        num_indices = []
        for i, text in enumerate(row_texts):
            if re.match(r'^\d+$', text):
                nums.append(int(text))
                num_indices.append(i)
        
        # El primer número suele ser el ID de la fila (ya lo comprobamos)
        if len(nums) < 3:
            return None
            
        # El nombre suele estar entre el ID (index 0) y la primera posición
        # Pero a veces el nombre tiene varias partes
        # Buscamos el primer número después del ID que sea una posición
        # En el catálogo, la posición empieza después del nombre.
        
        start_pos = None
        end_pos = None
        length = None
        pos_start_idx = -1
        
        # Buscamos una secuencia de al menos 2 o 3 números después del ID
        for i in range(1, len(num_indices) - 1):
            idx1 = num_indices[i]
            idx2 = num_indices[i+1]
            
            # Si están cerca en el array, probablemente son Inicio y Fin o Inicio y Longitud
            # En Prosa: Inicio, Fin, Longitud.
            # Ejemplo: ['1', 'BANCO EMISOR', '1', '05', '05', ...] -> nums=[1, 1, 5, 5]
            # ID=1, Inicio=1, Fin=5, Longitud=5
            
            # Intentamos detectar el bloque de posición
            if i + 1 < len(nums):
                # Caso: ID, ..., Inicio, Fin, Longitud
                # O Caso: ID, ..., Inicio, -, Fin, Longitud
                start_pos = nums[i]
                end_pos = nums[i+1]
                pos_start_idx = idx1
                break

        if start_pos is None:
            return None

        # El nombre es todo lo que hay entre el ID y la primera posición
        name_parts = row_texts[1:pos_start_idx]
        name = " ".join(name_parts).strip()
        
        if not name:
            return None

        return {
            "name": name,
            "position": [start_pos - 1, end_pos],
            "raw_row": row_texts
        }

    @staticmethod
    def infer_type(name, row_texts):
        full_text = " ".join(row_texts).lower()
        name_l = name.lower()
        
        if "importe" in name_l or "iva" in full_text or "monto" in full_text:
            return "money"
        if "paridad" in name_l:
            return "paridad"
        if "fecha" in name_l or "rrmmdd" in full_text:
            return "date"
        if "hora" in name_l:
            return "time"
        return "str"
