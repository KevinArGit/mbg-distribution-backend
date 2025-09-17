from flask import Flask
from Utils.db import init_db
from Routes.sync import sync_bp

app = Flask(__name__)

# Initialize DB
init_db()

# Register routes
app.register_blueprint(sync_bp, url_prefix="/api")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)

