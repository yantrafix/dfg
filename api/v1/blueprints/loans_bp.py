"""
DFG DEEP FINANCE GROUP - Loans Blueprint
Lending and borrowing management endpoints.
"""

from flask import Blueprint, request, jsonify

# Create blueprint
loans_bp = Blueprint('loans', __name__)


@loans_bp.route('', methods=['POST'])
def create_loan():
    """Create a new loan record (lending or borrowing)."""
    data = request.get_json()
    if not data or not data.get('counterparty_name'):
        return jsonify({
            'success': False,
            'error': {'code': 'ERR_VALIDATION', 'message': 'Counterparty name required'}
        }), 400
    
    is_lent = data.get('is_lent', True)  # True = money lent, False = money borrowed
    
    # TODO: Implement loan creation
    # - Validate interest rate is non-negative
    # - Validate start date is reasonable
    # - Create loans record
    # - Initialize outstanding_principal = principal_amount
    
    principal = data.get('principal_amount', 0)
    interest_rate = data.get('interest_rate', 0)
    calculation_method = data.get('interest_calculation_method', 'simple')
    
    return jsonify({
        'success': True,
        'data': {
            'id': 1,
            'counterparty_name': data['counterparty_name'],
            'counterparty_type': data.get('counterparty_type', 'individual'),
            'principal_amount': principal,
            'outstanding_principal': principal,
            'interest_rate': interest_rate,
            'interest_calculation_method': calculation_method,
            'is_lent': is_lent,
            'status': 'active'
        },
        'message': 'Loan created successfully'
    })


@loans_bp.route('', methods=['GET'])
def list_loans():
    """List all loans."""
    # TODO: Implement loan listing with authentication and filters
    # - Filter by status, is_lent, counterparty
    return jsonify({
        'success': True,
        'data': [],
        'message': 'Loan listing - authentication required'
    })


@loans_bp.route('/<int:loan_id>', methods=['GET'])
def get_loan(loan_id):
    """Get loan by ID with current status."""
    # TODO: Implement loan retrieval
    # - Return full loan details including accrued interest, payments
    return jsonify({
        'success': True,
        'data': {
            'id': loan_id,
            'counterparty_name': f'Counterparty {loan_id}',
            'principal_amount': 0,
            'outstanding_principal': 0,
            'interest_rate': 0,
            'interest_calculation_method': 'simple',
            'is_lent': True,
            'status': 'active',
            'interest_accrued': 0,
            'interest_received': 0
        }
    })


@loans_bp.route('/<int:loan_id>/payments', methods=['POST'])
def record_loan_payment():
    """Record a loan payment (principal + interest)."""
    data = request.get_json()
    if not data or not data.get('payment_amount'):
        return jsonify({
            'success': False,
            'error': {'code': 'ERR_VALIDATION', 'message': 'Payment amount required'}
        }), 400
    
    # TODO: Implement loan payment recording
    # - Split payment between principal and interest
    # - Update loan outstanding_principal and interest_accrued/received
    # - Create loan_payments record
    # - Create loan_payment_allocations records
    # - Post double-entry journal entries:
    #   - Debit Cash/Bank (for amount paid)
    #   - Credit Loan Receivable (principal portion)
    #   - Credit Interest Income (interest portion)
    
    allocated_principal = data.get('allocated_principal', data['payment_amount'])
    allocated_interest = data.get('allocated_interest', 0)
    
    return jsonify({
        'success': True,
        'data': {
            'payment_amount': data['payment_amount'],
            'allocated_principal': allocated_principal,
            'allocated_interest': allocated_interest
        },
        'message': 'Loan payment recorded successfully'
    })


@loans_bp.route('/<int:loan_id>/allocations', methods=['GET'])
def list_loan_allocations():
    """List loan payment allocations."""
    # TODO: Implement loan allocation listing
    return jsonify({
        'success': True,
        'data': [],
        'message': 'Loan allocation listing - authentication required'
    })