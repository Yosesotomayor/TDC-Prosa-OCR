from paddleocr import PaddleOCR
import pandas as pd

class ProsaOCRProcessor:
    def __init__(self):
        # En PaddleOCR 2.x, show_log=False es soportado
        self.ocr = PaddleOCR(use_angle_cls=True, lang='es', show_log=False)

    def extract_table_data(self, image_path):
        # cls=True permite detectar la orientación del texto
        result = self.ocr.ocr(image_path, cls=True)
        
        data = []
        if result and result[0]:
            for line in result[0]:
                box = line[0]
                text = line[1][0]
                center_y = (box[0][1] + box[2][1]) / 2
                center_x = (box[0][0] + box[1][0]) / 2
                data.append({"text": text, "x": center_x, "y": center_y})
        
        if not data:
            return []
            
        return self._cluster_rows(data)

    def _cluster_rows(self, data, threshold=10):
        df = pd.DataFrame(data).sort_values(by="y")
        rows = []
        current_row = []
        last_y = df.iloc[0]['y']

        for _, item in df.iterrows():
            if abs(item['y'] - last_y) > threshold:
                rows.append(sorted(current_row, key=lambda i: i['x']))
                current_row = []
            current_row.append(item)
            last_y = item['y']
        
        rows.append(sorted(current_row, key=lambda i: i['x']))
        return rows
