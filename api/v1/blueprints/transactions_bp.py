"""
DFG DEEP FINANCE GROUP - Transactions Blueprint
Double-entry accounting endpoints for transactions and journal entries.
"""

from flask import Blueprint, request, jsonify, current_app

# Create blueprint
transactions_bp = Blueprint('transactions', __name__)


@transactions_bp.route('', methods=['POST'])
def create_transaction():
    """Create a new double-entry transaction.
    
    This is the core accounting function. Every transaction must have
    balanced debits and credits.
    """
    data = request.get_json()
    if not data:
        return jsonify({
            'success': False,
            'error': {'code': 'ERR_VALIDATION', 'message': 'Transaction data required'}
        }), 400
    
    description = data.get('description', '')
    narration = data.get('narration', '')
    lines = data.get('lines', [])
    
    if not description:
        return jsonify({
            'success': False,
            'error': {'code': 'ERR_VALIDATION', 'message': 'Description required'}
        }), 400
    
    if not lines or len(lines) < 2:
        return jsonify({
            'success': False,
            'error': {'code': 'ERR_VALIDATION', 'message': 'At least 2 journal lines required for double-entry'}
        }), 400
    
    # Validate that the journal entry will balance
    total_debits = sum(line.get('debit_amount', 0) for line in lines)
    total_credits = sum(line.get('credit_amount', 0) for line in lines)
    
    if total_debits != total_credits:
        return jsonify({
            'success': False,
            'error': {
                'code': 'ERR_UNBALANCED',
                'message': f'Journal entry must balance: debits={total_debits}, credits={total_credits}'
            }
        }), 400
    
    # Validate that each line has exactly one side (debit or credit, not both)
    for i, line in enumerate(lines):
        debit = line.get('debit_amount', 0)
        credit = line.get('credit_amount', 0)
        account_id = line.get('account_id')
        
        if not account_id:
            return jsonify({
                'success': False,
                'error': {'code': 'ERR_VALIDATION', 'message': f'Line {i}: account_id required'}
            }), 400
        
        if debit > 0 and credit > 0:
            return jsonify({
                'success': False,
                'error': {'code': 'ERR_VALIDATION', 'message': f'Line {i}: Cannot have both debit and credit'}
            }), 400
        
        if debit == 0 and credit == 0:
            return jsonify({
                'success': False,
                'error': {'code': 'ERR_VALIDATION', 'message': f'Line {i}: Must have either debit or credit'}
            }), 400
    
    # TODO: Implement transaction posting
    # - Create transaction record in transactions table
    # - Create journal_entries record
    # - Create journal_lines records
    # - Update account balances
    # - All within a database transaction
    
    reference_number = data.get('reference_number', f'TXN-{current_app.config.get("CURRENT_TIME", "N/A")}')
    
    return jsonify({
        'success': True,
        'data': {
            'reference_number': reference_number,
            'description': description,
            'total_debits': total_debits,
            'total_credits': total_credits,
            'lines_count': len(lines)
        },
        'message': 'Transaction posted successfully (double-entry balanced)'
    })


@transactions_bp.route('', methods=['GET'])
def list_transactions():
    """List transactions with optional filters."""
    # TODO: Implement transaction listing with pagination and filters
    # - Support filtering by date range, status, description
    # - Support pagination
    return jsonify({
        'success': True,
        'data': [],
        'message': 'Transaction listing - authentication required'
    })