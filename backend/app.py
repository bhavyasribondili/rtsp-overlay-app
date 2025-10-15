from flask import Flask
from routes.overlay_routes import overlay_bp

app = Flask(__name__)

# Register overlay routes
app.register_blueprint(overlay_bp, url_prefix='/api')

if __name__ == '__main__':
    app.run(debug=True)
