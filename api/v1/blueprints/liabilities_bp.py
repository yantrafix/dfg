"""
DFG DEEP FINANCE GROUP - Liabilities Blueprint
Liability tracking and debt management endpoints.
"""

from flask import Blueprint, request, jsonify

# Create blueprint
liabilities_bp = Blueprint('liabilities', __name__)


@liabilities_bp.route('', methods=['GET'])
def list_liabilities():
    """List all liabilities for the current user."""
    # TODO: Implement liability listing with authentication and filters
    # - Filter by liability_type, status, short-term/long-term
    # - Include outstanding principal and interest
    return jsonify({
        'success': True,
        'data': [],
        'message': 'Liability listing - authentication required'
    })


@liabilities_bp.route('', methods=['POST'])
def create_liability():
    """Create a new liability record."""
    data = request.get_json()
    if not data or not data.get('name') or not data.get('liability_type'):
        return jsonify({
            'success': False,
            'error': {'code': 'ERR_VALIDATION', 'message': 'Name and liability type required'}
        }), 400
    
    liability_type = data.get('liability_type')
    valid_types = ('personal_loan', 'bank_loan', 'credit_card', 'payable', 'security_deposit', 'other')
    if liability_type not in valid_types:
        return jsonify({
            'success': False,
            'error': {'code': 'ERR_VALIDATION', 'message': f'Invalid liability type. Must be one of: {", ".join(valid_types)}'}
        }), 400
    
    # TODO: Implement liability creation
    # - Set outstanding_principal = original_principal initially
    # - Calculate minimum_monthly_payment if not provided
    # - Set due_day (day of month, default 5)
    # - Create liabilities record
    # - Post double-entry journal entry:
    #   - Credit Liability account (for amount borrowed)
    #   - Debit Cash/Bank account (for funds received)
    
    original_principal = data.get('original_principal', 0)
    interest_rate = data.get('interest_rate', 0)
    minimum_monthly_payment = data.get('minimum_monthly_payment', 0)
    due_day = data.get('due_day', 5)
    
    return jsonify({
        'success': True,
        'data': {
            'id': 1,
            'name': data['name'],
            'liability_type': liability_type,
            'original_principal': int(original_principal * 100) if original_principal else 0,
            'outstanding_principal': int(original_principal * 100) if original_principal else 0,
            'interest_rate': interest_rate,
            'minimum_monthly_payment': int(minimum_monthly_payment * 100) if minimum_monthly_payment else 0,
            'due_day': due_day,
            'status': data.get('status', 'active'),
            'is_short_term': data.get('is_short_term', False)
        },
        'message': 'Liability created successfully'
    })


@liabilities_bp.route('/<int:liability_id>', methods=['GET'])
def get_liability(liability_id):
    """Get liability by ID with payment status."""
    # TODO: Implement liability retrieval with current status
    # - Return outstanding principal, interest paid, minimum payment
    # - Calculate next due date based on due_day
    return jsonify({
        'success': True,
        'data': {
            'id': liability_id,
            'name': f'Liability {liability_id}',
            'liability_type': 'personal_loan',
            'original_principal': 0,
            'outstanding_principal': 0,
            'interest_rate': 0,
            'interest_paid': 0,
            'minimum_monthly_payment': 0,
            'due_day': 5,
            'status': 'active',
            'is_short_term': False
        }
    })


@liabilities_bp.route('/<int:liability_id>/payments', methods=['POST'])
def record_liability_payment():
    """Record a liability payment."""
    data = request.get_json()
    if not data or not data.get('payment_amount'):
        return jsonify({
            'success': False,
            'error': {'code': 'ERR_VALIDATION', 'message': 'Payment amount required'}
        }), 400
    
    # TODO: Implement liability payment recording
    # - Update liability outstanding_principal
    # - Update interest_paid
    # - Create liability_payments record
    # - Post double-entry journal entry:
    #   - Debit Liability account (reducing liability)
    #   - Debit Interest Expense (interest portion)
    #   - Credit Cash/Bank account (amount paid)
    
    allocated_principal = data.get('allocated_principal', data['payment_amount'])
    allocated_interest = data.get('allocated_interest', 0)
    
    return jsonify({
        'success': True,
        'data': {
            'payment_amount': data['payment_amount'],
            'allocated_principal': allocated_principal,
            'allocated_interest': allocated_interest
        },
        'message': 'Liability payment recorded successfully'
    })