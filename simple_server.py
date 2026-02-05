import http.server
import socketserver
import webbrowser
import threading
import time
import os

# Change to the portfolio directory
os.chdir(os.path.dirname(os.path.abspath(__file__)))

PORT = 5000
Handler = http.server.SimpleHTTPRequestHandler

def open_browser():
    # Wait a bit for the server to start
    time.sleep(1)
    webbrowser.open(f'http://localhost:{PORT}')

with socketserver.TCPServer(("", PORT), Handler) as httpd:
    print(f"Serving portfolio at port {PORT}")
    print("Your portfolio will open in your default browser shortly.")
    print("Press Ctrl+C to stop the server.")
    
    # Open browser in a separate thread
    threading.Thread(target=open_browser).start()
    
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nServer stopped.")
        print("Your portfolio files are ready in the 'portfolio' folder.")
        print("You can open index.html directly in your browser to view it locally.")