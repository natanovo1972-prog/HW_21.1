from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs
import os

HOST_NAME = "localhost"
SERVER_PORT = 8000

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CONTACTS_PATH = os.path.join(BASE_DIR, "templates", "contacts.html")

class MyServer(BaseHTTPRequestHandler):
    def do_GET(self):
        try:
            with open(CONTACTS_PATH, "r", encoding="utf-8") as file:
                html_content = file.read()

            self.send_response(200)
            self.send_header("Content-type", "text/html; charset=utf-8")
            self.end_headers()
            self.wfile.write(bytes(html_content, "utf-8"))
        except FileNotFoundError:
            self.send_error(404, "Файл contacts.html не найден")

    def do_POST(self):
        # 1. Узнаём длину пришедших данных в байтах
        content_length = int(self.headers.get("Content-Length", 0))
        # 2. Считываем и декодируем тело запроса в строку
        post_data = self.rfile.read(content_length).decode("utf-8")
        # 3. Преобразуем строку вида в словарь Python
        parsed_data = parse_qs(post_data)

        print(f"Имя: {parsed_data.get('name', [''])[0]}")
        print(f"Почта: {parsed_data.get('email', [''])[0]}")
        print(f"Сообщение: {parsed_data.get('message', [''])[0]}")

        self.do_GET()


if __name__ == "__main__":
    web_server = HTTPServer((HOST_NAME, SERVER_PORT), MyServer)
    print(f"Сервер запущен: http://{HOST_NAME}:{SERVER_PORT}")

    try:
        web_server.serve_forever()
    except KeyboardInterrupt:
        pass

    web_server.server_close()
    print("Сервер остановлен.")
