from flask import Flask, send_from_directory
import os

app = Flask(__name__,static_folder='static',static_url_path='/static')

# Serve the home page
@app.route('/')
def home():
    return send_from_directory(app.static_folder, 'index.html')

# Serve other HTML pages with pretty URLs
def serve_html(page):
    return send_from_directory(app.static_folder, f'{page}.html')

for page in ['our-story', 'photos', 'q-a', 'things-to-do', 'travel', 'save-the-date']:
    app.add_url_rule(f'/{page}', page, lambda page=page: serve_html(page))

# Serve all other static files (CSS, JS, images, photos)
@app.route('/<path:filename>')
def static_files(filename):
    return send_from_directory(app.static_folder, filename)

if __name__ == '__main__':
    app.run(debug=True) 