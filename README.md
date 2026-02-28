# AI Article Summarizer
This is a web application built with Python, Flask, HTML, and Docker. It uses the Google Gemini AI API to summarize long articles into 3 simple bullet points.

## How to run locally:
1. Clone this repository.
2. Create a `.env` file in the root directory and add your Google API key: `AI_API_KEY=your_key_here`
3. Build the Docker image: `docker build -t ai-summarizer .`
4. Run the container: `docker run -p 5000:5000 --env-file .env ai-summarizer`
5. Open `http://localhost:5000` in your browser.