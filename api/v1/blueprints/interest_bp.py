"""
DFG DEEP FINANCE GROUP - Interest Blueprint
Interest calculation and tracking endpoints.
"""

from flask import Blueprint, request, jsonify

# Create blueprint
interest_bp = Blueprint('interest', __name__)


@interest_bp.route('/calculate', methods=['POST'])
def calculate_interest():
    """Calculate interest for a loan or investment.
    
    Supports simple, compound, and daily interest methods.
    """
    data = request.get_json()
    if not data:
        return jsonify({
            'success': False,
            'error': {'code': 'ERR_VALIDATION', 'message': 'Calculation data required'}
        }), 400
    
    principal = data.get('principal', 0)
    rate = data.get('rate', 0)  # per annum or per period depending on method
    time = data.get('time', 0)  # number of periods
    method = data.get('method', 'simple')  # simple, compound, daily
    
    # Validate inputs
    if principal < 0:
        return jsonify({
            'success': False,
            'error': {'code': 'ERR_VALIDATION', 'message': 'Principal must be non-negative'}
        }), 400
    
    if rate < 0:
        return jsonify({
            'success': False,
            'error': {'code': 'ERR_VALIDATION', 'message': 'Interest rate must be non-negative'}
        }), 400
    
    if time < 0:
        return jsonify({
            'success': False,
            'error': {'code': 'ERR_VALIDATION', 'message': 'Time period must be non-negative'}
        }), 400
    
    if method not in ('simple', 'compound', 'daily'):
        return jsonify({
            'success': False,
            'error': {'code': 'ERR_VALIDATION', 'message': 'Invalid calculation method'}
        }), 400
    
    # Calculate interest
    if method == 'simple':
        # Simple interest: P × R × T / 100
        # For monthly: use rate/12 per month
        interest_amount = int(principal * rate * time / 100)
    elif method == 'compound':
        # Compound interest: P × (1 + R/100)^T - P
        # Simplified calculation
        import math
        interest_amount = int(principal * ((1 + rate / 100) ** time - 1))
    elif method == 'daily':
        # Daily interest: P × R/365 × days
        days = time if time > 0 else 1
        interest_amount = int(principal * rate * days / 365)
    
    return jsonify({
        'success': True,
        'data': {
            'principal': principal,
            'rate': rate,
            'time': time,
            'method': method,
            'interest_amount': interest_amount,
            'total_amount': principal + interest_amount
        },
        'message': f'Interest calculated using {method} method'
    })


@interest_bp.route('/history/<int:loan_id>', methods=['GET'])
def interest_calculation_history(loan_id):
    """Get interest calculation history for a loan."""
    # TODO: Implement history retrieval
    return jsonify({
        'success': True,
        'data': [],
        'message': 'Interest history - authentication required'
    })