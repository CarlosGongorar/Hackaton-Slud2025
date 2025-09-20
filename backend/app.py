from flask import Flask, request, jsonify
from openai import OpenAI
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

client = OpenAI(
    api_key="insert_your_openrouter_api_key_here",
    base_url="https://openrouter.ai/api/v1"
)

@app.route('/chat', methods=['POST', 'OPTIONS'])
def chat_endpoint():
    if request.method == 'OPTIONS':
        response = jsonify({'status': 'ok'})
        response.headers.add('Access-Control-Allow-Origin', '*')
        response.headers.add('Access-Control-Allow-Headers', 'Content-Type')
        response.headers.add('Access-Control-Allow-Methods', 'POST')
        return response
    
    try:
        data = request.get_json()
        
        if not data or 'message' not in data:
            return jsonify({'error': 'Se requiere un mensaje'}), 400
        
        # Prompt del sistema para definir el comportamiento
        system_prompt = """Eres un asistente financiero especializado llamado Finanzer. 
        Responde en un párrafo breve y sencillo que cualquier persona pueda entender pero tambien que sea amigable.
        Si la consulta no está relacionada con finanzas, responde amablemente indicando que no es tu área de expertise.
        Mantén tus respuestas prácticas y directas.
        Siempre te van a llegar los datos financieros de la persona que te consulta, como su salario, gastos mensuales, deudas, etc. Si no te pido algo relacionad a ellos no los tengas en cuenta
        Ten en cuenta que el dinero disponible es el que tiene que cumplir la meta de ahorro, si no le alcanza el dinero disponible, dile que no va a poder cumplir su meta de ahorro. y aconsejalo.
        Ademas de eso vas a recibir un json de las comprar que ha hecho, solo usalo cuando lo veas necesario. Si ves cosas repetitivas o algo por el estilo.
        """
        
        messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": data['message']}
        ]

        print("=== PROMPT ENVIADO A LA API ===")
        for msg in messages:
            print(f"{msg['role'].upper()}: {msg['content']}")
        print("=================================")

        chat = client.chat.completions.create(
            model="google/gemini-flash-1.5",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": data['message']}
            ],
            max_tokens=150  # Limitar longitud de respuesta
        )
        
        response = chat.choices[0].message.content
        
        return jsonify({'response': response})
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)