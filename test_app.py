"""Test script for DFG DEEP FINANCE GROUP Flask application."""
import sys
import os

# Add the project directory to the path
sys.path.insert(0, os.path.dirname(__file__))

from yourapplication import app

if __name__ == '__main__':
    print('DFG DEEP FINANCE GROUP - Flask Application Test')
    print('=' * 50)
    print(f'Application: {app.name}')
    print(f'Debug mode: {app.config.get("DEBUG", False)}')
    print()
    print('Registered Routes:')
    for rule in sorted(app.url_map.iter_rules(), key=lambda r: r.rule):
        methods = ', '.join(sorted(rule.methods)) if rule.methods else 'GET'
        print(f'  {rule.rule:40s} -> {rule.endpoint:20s} [{methods}]')
    print()
    print('Test passed: Application imports and routes configured successfully.')