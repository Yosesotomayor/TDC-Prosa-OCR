import zipfile
import os
from pathlib import Path

class ExcelImageExtractor:
    def __init__(self, excel_path: str, output_dir: str):
        self.excel_path = Path(excel_path)
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)

    def extract_all_images(self):
        if not self.excel_path.exists():
            raise FileNotFoundError(f"No se encontró el archivo: {self.excel_path}")

        images_found = 0
        with zipfile.ZipFile(self.excel_path, 'r') as archive:
            all_files = archive.namelist()
            image_files = [f for f in all_files if f.startswith('xl/media/')]

            for file_path in image_files:
                filename = os.path.basename(file_path)
                target_path = self.output_dir / filename
                
                with archive.open(file_path) as source, open(target_path, "wb") as target:
                    target.write(source.read())
                
                images_found += 1
                print(f"Extraída: {filename}")
        
        return images_found