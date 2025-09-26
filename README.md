# 🐕 Dog Name Generator API

Una API REST que genera nombres aleatorios para perritos basados en los intereses del usuario.

## Características

- Genera nombres de perritos inspirados en diferentes categorías
- Soporte para múltiples intereses: anime, películas, música, deportes, comida, naturaleza
- API REST simple y fácil de usar
- Respuestas en formato JSON

## Instalación

```bash
pip install -r requirements.txt
python app.py
```

## Endpoints

### GET /
Información general de la API

### GET /categories
Lista todas las categorías disponibles

### POST /generate
Genera nombres basados en el interés especificado

**Body:**
```json
{
  "interest": "anime",
  "count": 3
}
```

### GET /generate/{interest}?count=3
Genera nombres usando parámetros de URL

## Ejemplos de uso

### Generar nombres de anime
```bash
curl -X POST http://localhost:5000/generate \
  -H "Content-Type: application/json" \
  -d '{"interest": "anime", "count": 3}'
```

### Respuesta:
```json
{
  "interest": "anime",
  "generated_names": ["Goku", "Zoro", "Naruto"],
  "count": 3
}
```

## Categorías disponibles

- **anime**: Goku, Vegeta, Naruto, Sasuke, Luffy, Zoro...
- **movies**: Neo, Luke, Leia, Yoda, Simba...
- **music**: Elvis, Bowie, Freddie, Lennon...
- **sports**: Messi, Ronaldo, Jordan, Kobe...
- **food**: Taco, Pizza, Cookie, Sushi...
- **nature**: Forest, River, Mountain, Storm...
