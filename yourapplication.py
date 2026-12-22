"""
DFG DEEP FINANCE GROUP - Main Application
Flask application for Cloudflare Workers Python runtime.
"""

import os
from flask import Flask, jsonify, request


# Create Flask application
def create_app(config_name='development'):
    """
    Application factory pattern for Flask.
    Creates and configures the Flask application.
    
    :param config_name: Name of the configuration to use
    :return: Configured Flask application instance
    """
    app = Flask(__name__)
    app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'dev-secret-key')
    app.config['DEBUG'] = os.environ.get('FLASK_DEBUG', False)
    
    # Register blueprints and set up routes
    register_blueprints(app)
    
    # Set up error handlers
    setup_error_handlers(app)
    
    # Root endpoint
    @app.route('/')
    def index():
        return jsonify({
            'success': True,
            'message': 'DFG DEEP FINANCE GROUP API',
            'version': '1.0.0'
        })
    
    return app


def register_blueprints(app):
    """Register API blueprints."""
    # Import all blueprints - note: blueprints are in api.v1.blueprints subpackage
    from api.v1.blueprints.auth_bp import auth_bp
    from api.v1.blueprints.users_bp import users_bp
    from api.v1.blueprints.accounts_bp import accounts_bp
    from api.v1.blueprints.transactions_bp import transactions_bp
    from api.v1.blueprints.ledger_bp import ledger_bp
    from api.v1.blueprints.properties_bp import properties_bp
    from api.v1.blueprints.rental_units_bp import rental_units_bp
    from api.v1.blueprints.tenants_bp import tenants_bp
    from api.v1.blueprints.leases_bp import leases_bp
    from api.v1.blueprints.rent_bp import rent_bp
    from api.v1.blueprints.loans_bp import loans_bp
    from api.v1.blueprints.interest_bp import interest_bp
    from api.v1.blueprints.contacts_bp import contacts_bp
    from api.v1.blueprints.settlements_bp import settlements_bp
    from api.v1.blueprints.expenses_bp import expenses_bp
    from api.v1.blueprints.budgets_bp import budgets_bp
    from api.v1.blueprints.assets_bp import assets_bp
    from api.v1.blueprints.liabilities_bp import liabilities_bp
    from api.v1.blueprints.calculators_bp import calculators_bp
    from api.v1.blueprints.reminders_bp import reminders_bp
    from api.v1.blueprints.notifications_bp import notifications_bp
    from api.v1.blueprints.reports_bp import reports_bp
    from api.v1.blueprints.documents_bp import documents_bp
    
    # Register all blueprints with versioned prefix
    api_prefix = '/api/v1'
    blueprints = [
        auth_bp, users_bp, accounts_bp, transactions_bp, ledger_bp,
        properties_bp, rental_units_bp, tenants_bp, leases_bp, rent_bp,
        loans_bp, interest_bp, contacts_bp, settlements_bp,
        expenses_bp, budgets_bp, assets_bp, liabilities_bp,
        calculators_bp, reminders_bp, notifications_bp, reports_bp, documents_bp
    ]
    
    for bp in blueprints:
        app.register_blueprint(bp, url_prefix=api_prefix)
    
    return blueprints


def setup_error_handlers(app):
    """Set up error handlers."""
    
    @app.errorhandler(404)
    def not_found(error):
        return jsonify({
            'success': False,
            'error': {'code': 'ERR_NOT_FOUND', 'message': 'Not found'}
        }), 404
    
    @app.errorhandler(500)
    def internal_error(error):
        return jsonify({
            'success': False,
            'error': {'code': 'ERR_INTERNAL', 'message': 'Internal server error'}
        }), 500


# Create app at module level for WSGI compatibility (Render, gunicorn)
# This allows Render to use: gunicorn yourapplication:app
app = create_app()

# For Cloudflare Workers compatibility - wsgi entry point
# The wrangler.toml configuration will handle the WSGI integration

if __name__ == '__main__':
    # Development mode - run directly
    debug = os.environ.get('FLASK_DEBUG', '').lower() in ('true', '1', 'yes')
    host = os.environ.get('FLASK_HOST', '0.0.0.0')
    port = int(os.environ.get('FLASK_PORT', 8080))
    
    app.run(host=host, port=port, debug=debug)