from extractor import ExcelImageExtractor
from processor import ProsaOCRProcessor
from parser import ConfigParser
import json, os
from pathlib import Path
from dotenv import load_dotenv
load_dotenv()

def run_full_extraction():
    EXCEL_FILE = os.getenv("EXCEL_PATH")
    IMAGE_TEMP_DIR = "input_images"
    CONFIG_OUTPUT = os.getenv("OUTPUT_JSON")

    print("--- Paso 1: Extrayendo imágenes del catálogo ---")
    extractor = ExcelImageExtractor(EXCEL_FILE, IMAGE_TEMP_DIR)
    num_images = extractor.extract_all_images()
    print(f"Total de imágenes listas para OCR: {num_images}")

    proc = ProsaOCRProcessor()
    parser = ConfigParser()
    config_final = {"columns": {}}

    image_paths = sorted(Path(IMAGE_TEMP_DIR).glob("*.png"))
    for img_path in image_paths:
        print(f"--- Paso 2: Analizando {img_path.name} con PaddleOCR ---")
        rows = proc.extract_table_data(str(img_path))

        for i, row in enumerate(rows):
            texts = [item['text'] for item in row]
            parsed = parser.parse_row(texts)

            if parsed:
                base_col_name = parsed['name'].lower().replace(" ", "_")
                # Limpiar caracteres extraños del nombre de columna
                base_col_name = "".join(c for c in base_col_name if c.isalnum() or c == "_")
                
                col_name = base_col_name
                counter = 1
                while col_name in config_final["columns"]:
                    col_name = f"{base_col_name}_{counter}"
                    counter += 1
                
                config_final["columns"][col_name] = {
                    "posicion": parsed['position'],
                    "tipo": parser.infer_type(parsed['name'], texts),
                    "descripcion_original": parsed['name']
                }
                print(f"  [OK] Detectado: {col_name} -> {parsed['position']}")

    # Asegurar que el directorio de salida existe
    Path(CONFIG_OUTPUT).parent.mkdir(parents=True, exist_ok=True)

    with open(CONFIG_OUTPUT, "w", encoding="utf-8") as f:
        json.dump(config_final, f, indent=4, ensure_ascii=False)
    
    print(f"--- Pipeline Finalizado: JSON generado en {CONFIG_OUTPUT} ---")

if __name__ == "__main__":
    run_full_extraction()
