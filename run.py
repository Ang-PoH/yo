from flask import Flask
from app.routes.upload import upload_bp
from app.config import Config

app = Flask(__name__)
app.register_blueprint(upload_bp)

if __name__ == "__main__":
    app.run(host=Config.HOST, port=Config.PORT, debug=Config.DEBUG)
