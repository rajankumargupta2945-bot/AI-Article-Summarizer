import os
from flask import Flask, render_template, request
from dotenv import load_dotenv
import google.generativeai as genai

# Load environment variables
load_dotenv()
my_api_key = os.getenv("AI_API_KEY")

# Configure the AI
genai.configure(api_key=my_api_key)
model = genai.GenerativeModel('gemini-2.5-flash')

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/summarize', methods=['POST'])
def summarize_article():
    # 1. Get the text the user pasted into the HTML form
    article = request.form['article_text']
    
    # 2. Give the AI strict instructions
    prompt = f"Summarize the following text into exactly 3 easy-to-read bullet points:\n\n{article}"
    
    # 3. Get the response from the AI
    try:
        response = model.generate_content(prompt)
        ai_summary = response.text
    except Exception as e:
        ai_summary = f"An error occurred: {str(e)}"
    
    # 4. Send the summary back to the HTML page
    return render_template('index.html', summary=ai_summary)

if __name__ == '__main__':
    # Run the app on all network interfaces (0.0.0.0) so Docker can expose it
    app.run(host='0.0.0.0', port=5000, debug=True)