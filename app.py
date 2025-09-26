from flask import Flask, jsonify, request
import random

app = Flask(__name__)

# Base de datos de nombres por categoría
DOG_NAMES = {
    "anime": [
        "Goku", "Vegeta", "Naruto", "Sasuke", "Luffy", "Zoro", "Ichigo", 
        "Natsu", "Saitama", "Tanjiro", "Nezuko", "Pikachu", "Charizard",
        "Kakashi", "Itachi", "Jiraiya", "Tsunade", "Sakura", "Hinata"
    ],
    "movies": [
        "Neo", "Luke", "Leia", "Yoda", "Simba", "Mufasa", "Woody", "Buzz",
        "Marty", "Doc", "Rocky", "Apollo", "Rambo", "Terminator", "Matrix",
        "Gandalf", "Frodo", "Aragorn", "Legolas"
    ],
    "music": [
        "Elvis", "Bowie", "Freddie", "Lennon", "McCartney", "Hendrix",
        "Mozart", "Beethoven", "Bach", "Jazz", "Blues", "Rock", "Pop",
        "Melody", "Harmony", "Rhythm", "Beat"
    ],
    "sports": [
        "Messi", "Ronaldo", "Pele", "Maradona", "Jordan", "Kobe", "LeBron",
        "Tiger", "Serena", "Federer", "Nadal", "Bolt", "Ali", "Tyson",
        "Brady", "Mahomes"
    ],
    "food": [
        "Taco", "Pizza", "Burger", "Cookie", "Muffin", "Pancake", "Waffle",
        "Sushi", "Ramen", "Pasta", "Cheese", "Bacon", "Honey", "Pepper",
        "Cinnamon", "Vanilla"
    ],
    "nature": [
        "Forest", "River", "Mountain", "Ocean", "Storm", "Thunder", "Lightning",
        "Sunny", "Cloudy", "Misty", "Rocky", "Sandy", "Woody", "Leafy",
        "Pebble", "Stone"
    ]
}

@app.route('/')
def home():
    return jsonify({
        "message": "🐕 Dog Name Generator API",
        "description": "Generate random dog names based on your interests!",
        "endpoints": {
            "/generate": "POST - Generate dog names",
            "/categories": "GET - List available categories"
        }
    })

@app.route('/categories', methods=['GET'])
def get_categories():
    return jsonify({
        "categories": list(DOG_NAMES.keys()),
        "total_names": sum(len(names) for names in DOG_NAMES.values())
    })

@app.route('/generate', methods=['POST'])
def generate_names():
    data = request.get_json()
    
    if not data:
        return jsonify({"error": "No data provided"}), 400
    
    interest = data.get('interest', '').lower()
    count = data.get('count', 1)
    
    if count > 10:
        count = 10
    
    if interest not in DOG_NAMES:
        return jsonify({
            "error": f"Interest '{interest}' not found",
            "available_categories": list(DOG_NAMES.keys())
        }), 400
    
    names = random.sample(DOG_NAMES[interest], min(count, len(DOG_NAMES[interest])))
    
    return jsonify({
        "interest": interest,
        "generated_names": names,
        "count": len(names)
    })

@app.route('/generate/<interest>', methods=['GET'])
def generate_names_get(interest):
    interest = interest.lower()
    count = request.args.get('count', 1, type=int)
    
    if count > 10:
        count = 10
    
    if interest not in DOG_NAMES:
        return jsonify({
            "error": f"Interest '{interest}' not found",
            "available_categories": list(DOG_NAMES.keys())
        }), 400
    
    names = random.sample(DOG_NAMES[interest], min(count, len(DOG_NAMES[interest])))
    
    return jsonify({
        "interest": interest,
        "generated_names": names,
        "count": len(names)
    })

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
