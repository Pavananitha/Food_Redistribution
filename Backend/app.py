from flask import Flask, jsonify
from flask_cors import CORS
from flask_jwt_extended import JWTManager
from config import Config

# Import Blueprints
from routes.auth_routes import auth_bp
from routes.donation_routes import donation_bp
from routes.request_routes import request_bp
from routes.admin_routes import admin_bp
from routes.notification_routes import notification_bp
from routes.message_routes import message_bp
from routes.user_routes import user_bp

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    # Enable CORS for all routes (important for React frontend to communicate)
    CORS(app, resources={r"/api/*": {"origins": "*"}})

    # Setup the JWT Manager
    jwt = JWTManager(app)

    # Register Blueprints with strict_slashes=False to prevent CORS preflight redirect issues
    app.register_blueprint(auth_bp, url_prefix='/api/auth')
    app.register_blueprint(donation_bp, url_prefix='/api/donations')
    app.register_blueprint(request_bp, url_prefix='/api/requests')
    app.register_blueprint(admin_bp, url_prefix='/api/admin')
    app.register_blueprint(notification_bp, url_prefix='/api/notifications')
    app.register_blueprint(message_bp, url_prefix='/api/messages')
    app.register_blueprint(user_bp, url_prefix='/api/users')
    
    # Disable strict slashes for all routes to prevent redirects
    app.url_map.strict_slashes = False

    @app.route('/health', methods=['GET'])
    def health_check():
        return jsonify({"status": "healthy", "message": "Server is up and running"}), 200

    @app.errorhandler(404)
    def not_found(e):
        return jsonify(error="Resource not found"), 404

    @app.errorhandler(500)
    def internal_error(e):
        # Return actual error message for debugging
        return jsonify(error=str(e)), 500

    return app

if __name__ == '__main__':
    app = create_app()
    app.run(host='0.0.0.0', port=5001, debug=True)
