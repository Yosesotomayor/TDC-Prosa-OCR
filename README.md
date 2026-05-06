# TDC Prosa OCR

Pipeline de procesamiento automatizado para la extracción y estructuración de metadatos desde catálogos técnicos de Prosa en formato Excel (XLSM).

## Descripción

Este proyecto automatiza la conversión de especificaciones de archivos planos contenidas en imágenes dentro de libros de Excel a esquemas de configuración JSON. Utiliza técnicas de visión artificial y OCR para identificar posiciones, longitudes y tipos de datos, facilitando la integración de sistemas legados.

## Características

- Extracción automatizada de recursos multimedia desde archivos .xlsm.
- Procesamiento de imágenes mediante PaddleOCR optimizado para tablas técnicas.
- Algoritmo de clustering para la reconstrucción de filas y columnas basado en coordenadas espaciales.
- Motor de parsing con soporte para nombres de campo fragmentados y deduplicación automática.
- Generación de esquemas JSON estructurados con mapeo de posiciones (offset/limit).

## Requisitos

- Python 3.12+
- PaddlePaddle 2.6.2
- PaddleOCR 2.10.0
- OpenCV / Pandas

## Instalación y Uso

El proyecto utiliza `uv` para la gestión de dependencias:

```bash
# Sincronizar dependencias
uv sync

# Ejecutar el pipeline
uv run python src/main.py

# Ejecutar pruebas unitarias
uv run python tests/test_parser.py
```

## Estructura del Proyecto

- `src/`: Lógica central (Extractor, Processor, Parser).
- `data/`: Directorio para el catálogo de entrada.
- `output/`: Configuración generada en formato JSON.
- `tests/`: Suite de pruebas para validación del parser.
