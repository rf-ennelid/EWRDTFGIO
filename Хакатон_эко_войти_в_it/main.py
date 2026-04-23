import webbrowser
import uvicorn
from fastapi import FastAPI
from fastapi.responses import HTMLResponse, FileResponse
import os
app = FastAPI()
HTML_FILE = r"vhod.html"
@app.get("/")
async def root():
    if os.path.exists(HTML_FILE):
        return FileResponse(HTML_FILE)
    else:
        return HTMLResponse(content=f"""
        <h1>Ошибка 404</h1>
        <p>Файл не найден: {HTML_FILE}</p>
        """, status_code=404)
# Если в HTML есть ссылки на другие файлы (CSS, JS, картинки)
@app.get("/{filename}")
async def serve_files(filename: str):
    file_path = os.path.join(r"C:\Users\1\Desktop\Хакатон_эко_войти_в_it", filename)
    if os.path.exists(file_path):
        return FileResponse(file_path)
    else:
        return HTMLResponse(content="<h1>Файл не найден</h1>", status_code=404)
if __name__ == "__main__":
    webbrowser.open("http://127.0.0.1:8000")
    uvicorn.run(app, host="127.0.0.1", port=8000)