# Consumo de API JSONPlaceholder

CRUD de posts, comments, albums, photos, todos y users.

## Ejecutar
    python3 -m venv venv
    source venv/bin/activate
    pip install -r requirements.txt
    python main.py

## Estructura
- `auxiliares/`: URL de cada recurso
- `negocio/`: solicitudes HTTP y procesamiento de respuestas
- `presentacion/`: menús, validaciones y resultados
- `main.py`: punto de entrada
