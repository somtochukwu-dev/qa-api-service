from flask import Flask
from routes.users import users_bp
from routes.orders import orders_bp

def create_app():
    app = Flask(__name__)
    app.register_blueprint(users_bp, url_prefix="/users")
    app.register_blueprint(orders_bp, url_prefix="/orders")
    return app

if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)

