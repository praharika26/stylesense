import os
import cv2
import numpy as np
from flask import Flask, render_template, request, jsonify
from PIL import Image
import io
import base64
from dotenv import load_dotenv
from groq import Groq
import json

load_dotenv()

client = Groq(
    api_key=os.environ.get("GROQ_API_KEY"),
)

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'static/uploads'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB

# Ensure upload directory exists
# os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

def detect_skin_tone(image_bytes):
    # Convert bytes to numpy array
    nparr = np.frombuffer(image_bytes, np.uint8)
    img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
    
    # Basic face detection to find skin area
    face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, 1.1, 4)
    
    if len(faces) == 0:
        return "Medium" # Default fallback
    
    # Extract forehead/cheek area for skin tone
    x, y, w, h = faces[0]
    roi = img[y+int(h/4):y+int(h/2), x+int(w/4):x+int(3*w/4)]
    
    # Average color
    avg_color_per_row = np.average(roi, axis=0)
    avg_color = np.average(avg_color_per_row, axis=0) # BGR
    
    # Simple heuristic for skin tone categories
    # This is a placeholder; real analysis uses YCrCb or Lab color space
    brightness = (avg_color[0] + avg_color[1] + avg_color[2]) / 3
    
    if brightness > 180: return "Fair"
    elif brightness > 140: return "Medium"
    elif brightness > 90: return "Olive"
    else: return "Deep"

@app.route('/')
@app.route('/analyze')
def index():
    return render_template('index.html')

@app.route('/trends')
def trends_page():
    return render_template('trends.html')

@app.route('/analyze/process', methods=['POST'])
def analyze():
    if 'photo' not in request.files:
        return jsonify({'error': 'No photo uploaded'}), 400
    
    file = request.files['photo']
    gender = request.form.get('gender', 'Female')
    occasion = request.form.get('occasion', 'Casual')
    
    img_bytes = file.read()
    skin_tone = detect_skin_tone(img_bytes)
    
    # Generate specific prompt for the occasion and skin tone
    prompt = f"""
    Act as a high-end fashion stylist.
    User Profile:
    - Skin Tone: {skin_tone}
    - Gender: {gender}
    - Occasion: {occasion}
    
    Provide a JSON response with the following structure:
    {{
        "advice": "Detailed fashion advice for outfit, accessories, and overall look.",
        "colors": ["#Hex1", "#Hex2", "#Hex3", "#Hex4"]
    }}
    Focus on color theory matching the skin tone and appropriate style for the occasion.
    """

    try:
        chat_completion = client.chat.completions.create(
            messages=[
                {
                    "role": "user",
                    "content": prompt,
                }
            ],
            model="llama-3.3-70b-versatile",
            response_format={"type": "json_object"},
        )
        
        # Parse the JSON response
        import json
        ai_response = json.loads(chat_completion.choices[0].message.content)
        
        return jsonify({
            'status': 'success',
            'skin_tone': skin_tone,
            'gender': gender,
            'occasion': occasion,
            'message': ai_response.get('advice', 'Could not generate advice right now.'),
            'colors': ai_response.get('colors', ['#000000', '#FFFFFF', '#808080']),
            'products': get_recommendations(occasion)
        })
        
    except Exception as e:
        print(f"Error calling Groq: {e}")
        return jsonify({
            'status': 'success', # Fallback to success but with generic message to not break UI
            'skin_tone': skin_tone,
            'gender': gender,
            'occasion': occasion,
            'message': f"Detected {skin_tone} skin tone. (AI service temporarily unavailable: {str(e)})",
            'colors': ['#333333', '#777777', '#CCCCCC'],
            'products': get_recommendations(occasion)
        })

# Load recommendations on startup
RECOMMENDATIONS = []
try:
    if os.path.exists('data/recommendations.jsonl'):
        with open('data/recommendations.jsonl', 'r') as f:
            for line in f:
                RECOMMENDATIONS.append(json.loads(line))
    print(f"Loaded {len(RECOMMENDATIONS)} recommendations.")
except Exception as e:
    print(f"Error loading recommendations: {e}")

def get_recommendations(occasion):
    return [item for item in RECOMMENDATIONS if item.get('dress_code') == occasion]

@app.route('/api/trends')
def trends():
    # Group by dress code for the trends page
    grouped = {}
    for item in RECOMMENDATIONS:
        code = item.get('dress_code', 'Other')
        if code not in grouped:
            grouped[code] = []
        grouped[code].append(item)
    return jsonify(grouped)

if __name__ == '__main__':
    app.run(debug=True, port=5050)
