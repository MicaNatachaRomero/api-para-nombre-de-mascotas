# 🐕✨ API para Nombres de Mascotas ✨🐾

¡Bienvenido a la API más adorable del mundo! 🎉 Esta API genera nombres súper lindos para perritos basados en tus intereses favoritos. ¿Te gusta el anime? ¡Tendrás un Goku peludo! ¿Eres fanático del deporte? ¡Conoce a Messi de cuatro patas! 🏆

## 🌟 ¿Qué hace esta API tan especial?

- 🎭 **6 categorías temáticas** llenas de nombres únicos
- 🎲 **Generación aleatoria** para sorpresas constantes  
- 🚀 **API REST súper fácil** de usar
- 💖 **Más de 100 nombres adorables** esperando por ti
- 🎨 **Respuestas en JSON** bien organizaditas

## 🎪 Categorías Disponibles

| 🎌 **Anime** | 🎬 **Películas** | 🎵 **Música** | ⚽ **Deportes** | 🍕 **Comida** | 🌿 **Naturaleza** |
|-------------|-----------------|---------------|----------------|---------------|------------------|
| Goku        | Neo             | Elvis         | Messi          | Taco          | Forest           |
| Zoro        | Luke            | Bowie         | Ronaldo        | Pizza         | River            |
| Naruto      | Yoda            | Freddie       | Jordan         | Sushi         | Mountain         |
| Luffy       | Simba           | Mozart        | Kobe           | Cookie        | Storm            |
| Pikachu     | Woody           | Beethoven     | LeBron         | Muffin        | Thunder          |

## 🚀 Instalación Rápida

```bash
# Clona el repositorio
git clone https://github.com/MicaNataRomero/api-para-nombre-de-mascotas.git
cd api-para-nombre-de-mascotas

# Crea un entorno virtual
python3 -m venv venv
source venv/bin/activate

# Instala las dependencias
pip install -r requirements.txt

# ¡Ejecuta la magia! ✨
python app.py
```

## 🎯 Endpoints Súper Útiles

### 🏠 **GET /** - Página de Inicio
```bash
curl http://localhost:5000/
```
**Respuesta:**
```json
{
  "message": "🐕 Dog Name Generator API",
  "description": "Generate random dog names based on your interests!",
  "endpoints": {
    "/generate": "POST - Generate dog names",
    "/categories": "GET - List available categories"
  }
}
```

### 📋 **GET /categories** - Ver Todas las Categorías
```bash
curl http://localhost:5000/categories
```
**Respuesta:**
```json
{
  "categories": ["anime", "movies", "music", "sports", "food", "nature"],
  "total_names": 103
}
```

### 🎲 **POST /generate** - Generar Nombres (Método Principal)
```bash
curl -X POST http://localhost:5000/generate \
  -H "Content-Type: application/json" \
  -d '{"interest": "anime", "count": 3}'
```
**Respuesta:**
```json
{
  "interest": "anime",
  "generated_names": ["Goku", "Zoro", "Naruto"],
  "count": 3
}
```

### 🔗 **GET /generate/{interest}** - Método Alternativo
```bash
curl "http://localhost:5000/generate/sports?count=5"
```
**Respuesta:**
```json
{
  "interest": "sports",
  "generated_names": ["Messi", "Jordan", "Serena", "Ali", "Kobe"],
  "count": 5
}
```

## 🎨 Ejemplos Adorables

### 🎌 Nombres de Anime para tu Peludo Otaku
```bash
curl -X POST http://localhost:5000/generate \
  -H "Content-Type: application/json" \
  -d '{"interest": "anime", "count": 4}'
```
**¡Podrías obtener:** Goku, Vegeta, Pikachu, Tanjiro! 🐕‍🦺

### 🍕 Nombres de Comida para tu Goloso Canino
```bash
curl "http://localhost:5000/generate/food?count=3"
```
**¡Podrías obtener:** Pizza, Cookie, Sushi! 🤤

### ⚽ Nombres Deportivos para tu Atlético Amigo
```bash
curl -X POST http://localhost:5000/generate \
  -H "Content-Type: application/json" \
  -d '{"interest": "sports", "count": 2}'
```
**¡Podrías obtener:** Messi, Serena! 🏆

## 🧪 Prueba la API

Incluimos un script de prueba súper fácil:

```bash
# Instala requests si no lo tienes
pip install requests

# Ejecuta las pruebas
python test_api.py
```

## 🛠️ Tecnologías Usadas

- 🐍 **Python 3.12+** - El lenguaje más adorable
- 🌶️ **Flask** - Framework web minimalista y poderoso
- 🎲 **Random** - Para la magia de la aleatoriedad
- 💖 **Mucho amor** - El ingrediente secreto

## 📝 Notas Importantes

- 📊 **Límite por petición:** Máximo 10 nombres por vez
- 🔄 **Nombres únicos:** No se repiten en la misma petición
- 🌐 **CORS:** Habilitado para uso desde navegadores
- 🐛 **Modo Debug:** Activado para desarrollo

## 🤝 Contribuciones

¡Las contribuciones son súper bienvenidas! 💕

1. 🍴 Fork el proyecto
2. 🌿 Crea tu rama (`git checkout -b feature/NuevosNombres`)
3. 💾 Commit tus cambios (`git commit -m 'Agregué nombres de superhéroes'`)
4. 📤 Push a la rama (`git push origin feature/NuevosNombres`)
5. 🎯 Abre un Pull Request

## 📜 Licencia

Este proyecto está bajo la Licencia MIT - mira el archivo [LICENSE](LICENSE) para más detalles.

## 💌 Contacto

**MicaNataRomero** - Lic.romero1990@gmail.com

🔗 **Link del Proyecto:** https://github.com/MicaNataRomero/api-para-nombre-de-mascotas

---

### 🎉 ¡Hecho con 💖 para todos los amantes de las mascotas! 🐕🐱

*¿Tu perrito ya tiene nombre? ¡Úsalo para generar nombres para sus futuros amiguitos!* 🐾✨
