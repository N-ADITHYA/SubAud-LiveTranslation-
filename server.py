from fastapi import FastAPI, WebSocket
from fastapi.staticfiles import StaticFiles
import argostranslate.translate
import uvicorn

app = FastAPI()

# Serve static files (HTML, CSS, JS)
app.mount("/static", StaticFiles(directory="static"), name="static")

# Function to translate English to Hindi
def translate_text(text):
    return argostranslate.translate.translate(text, "en", "hi")

@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    while True:
        data = await websocket.receive_text()
        translated = translate_text(data)
        print(f"Translated: {translated}")
        await websocket.send_text(translated)

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
