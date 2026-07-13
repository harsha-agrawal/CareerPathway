import ollama
import json

def get_learning_path(topic):
    """
    Communicates with Ollama (Qwen 2.5) to generate a structured 
    learning path in JSON format.
    """
    system_instruction = (
        "You are an expert tutor. Provide a 5-step learning path for the given topic. "
        "Return ONLY a raw JSON object with this structure: "
        '{"steps": [{"milestone": "...", "explanation": "...", "search_query": "..."}]}. '
        "Do not include any conversational filler."
    )
    
    try:
        # Use the exact tag from your 'ollama list'
        response = ollama.chat(
            model='qwen2.5-coder:latest', 
            messages=[
                {'role': 'system', 'content': 'You are a JSON generator. Respond only with valid JSON.'},
                {'role': 'user', 'content': f"Create a 5-step learning path for {topic}. Use this JSON structure: {{\"steps\": [{{\"milestone\": \"\", \"explanation\": \"\", \"search_query\": \"\"}}]}}"}
            ]
        )
        
        # Extract and clean the content
        content = response['message']['content'].strip()
        
        # Remove potential markdown code block markers if the model adds them
        if content.startswith("```json"):
            content = content[7:-3]
        elif content.startswith("```"):
            content = content[3:-3]
            
        return json.loads(content)
        
    except Exception as e:
        # Returning a dummy structure or re-raising allows the UI to handle errors
        print(f"Error in engine.py: {e}")
        return None