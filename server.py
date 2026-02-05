from flask import Flask, send_from_directory
import webbrowser
import threading
import time
import os

app = Flask(__name__)

@app.route('/')
def serve_index():
    return send_from_directory('.', 'index.html')

@app.route('/<path:path>')
def serve_static(path):
    if path.endswith('.css'):
        return send_from_directory('.', path, mimetype='text/css')
    elif path.endswith('.js'):
        return send_from_directory('.', path, mimetype='application/javascript')
    elif path.endswith('.html'):
        return send_from_directory('.', path, mimetype='text/html')
    elif path.startswith('images/'):
        return send_from_directory('.', path)
    else:
        return send_from_directory('.', path)

def open_browser():
    # Wait a bit for the server to start
    time.sleep(1)
    webbrowser.open('http://localhost:5000')

if __name__ == '__main__':
    # Open browser in a separate thread
    threading.Thread(target=open_browser).start()
    
    print("Starting portfolio server...")
    print("Your portfolio will open in your default browser shortly.")
    print("Press Ctrl+C to stop the server.")
    
    app.run(port=5000, debug=False)