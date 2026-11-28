from flask import Flask
from routes.chat_routes import chat_bp
from utils.error_handler import register_error_handlers
from flask_cors import CORS

app = Flask(__name__)
CORS(app)
# Register routes
app.register_blueprint(chat_bp, url_prefix="/api")

# Register global error handler
register_error_handlers(app)

if __name__ == "__main__":
    app.run(debug=False,port=5001)