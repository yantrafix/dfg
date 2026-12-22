"""
DFG DEEP FINANCE GROUP - Calculators Blueprint
Financial calculator module with reusable calculation functions.
"""

from flask import Blueprint, request, jsonify
import math


# Create blueprint
calculators_bp = Blueprint('calculators', __name__)


@calculators_bp.route('/simple-interest', methods=['POST'])
def simple_interest():
    """Calculate simple interest.
    
    Principal × Rate × Time / 100
    """
    data = request.get_json()
    if not data:
        return jsonify({
            'success': False,
            'error': {'code': 'ERR_VALIDATION', 'message': 'Calculation data required'}
        }), 400
    
    principal = data.get('principal', 0)
    rate = data.get('rate', 0)
    time = data.get('time', 0)
    
    if principal < 0 or rate < 0 or time < 0:
        return jsonify({
            'success': False,
            'error': {'code': 'ERR_VALIDATION', 'message': 'Values must be non-negative'}
        }), 400
    
    # Simple interest: P × R × T / 100
    # Store as paise (integer)
    interest = int(principal * rate * time / 100)
    total = principal + interest
    
    return jsonify({
        'success': True,
        'data': {
            'principal': principal,
            'rate': rate,
            'time': time,
            'method': 'simple',
            'interest_amount': interest,
            'total_payable': total
        },
        'message': 'Simple interest calculated successfully'
    })


@calculators_bp.route('/compound-interest', methods=['POST'])
def compound_interest():
    """Calculate compound interest.
    
    Principal × (1 + Rate/100)^Time - Principal
    """
    data = request.get_json()
    if not data:
        return jsonify({
            'success': False,
            'error': {'code': 'ERR_VALIDATION', 'message': 'Calculation data required'}
        }), 400
    
    principal = data.get('principal', 0)
    rate = data.get('rate', 0)
    time = data.get('time', 0)
    compounding = data.get('compounding', 'annual')
    
    if principal < 0 or rate < 0 or time < 0:
        return jsonify({
            'success': False,
            'error': {'code': 'ERR_VALIDATION', 'message': 'Values must be non-negative'}
        }), 400
    
    # Compound interest calculation
    # A = P × (1 + r/n)^(nt)
    # where r = annual rate % , n = compounding frequency
    n = 1  # default: annual compounding
    if compounding == 'monthly':
        n = 12
    elif compounding == 'daily':
        n = 365
    
    # A = P × (1 + r/100/n)^(n×t)
    # Convert rate from percentage to decimal for calculation
    r = rate / 100
    amount = principal * (1 + r / n) ** (n * time)
    interest = amount - principal
    interest = int(interest)  # round to paise
    total = principal + interest
    
    return jsonify({
        'success': True,
        'data': {
            'principal': principal,
            'rate': rate,
            'time': time,
            'compounding': compounding,
            'n': n,
            'interest_amount': interest,
            'total_amount': total
        },
        'message': 'Compound interest calculated successfully'
    })


@calculators_bp.route('/emi', methods=['POST'])
def calculate_emi():
    """Calculate Equated Monthly Installment (EMI).
    
    EMI = P × r × (1+r)^n / ((1+r)^n - 1)
    where r = monthly interest rate, n = number of months
    """
    data = request.get_json()
    if not data:
        return jsonify({
            'success': False,
            'error': {'code': 'ERR_VALIDATION', 'message': 'Calculation data required'}
        }), 400
    
    principal = data.get('principal', 0)
    annual_rate = data.get('annual_rate', 0)
    tenure_months = data.get('tenure_months', 0)
    
    if principal <= 0 or annual_rate < 0 or tenure_months <= 0:
        return jsonify({
            'success': False,
            'error': {'code': 'ERR_VALIDATION', 'message': 'Principal > 0, tenure > 0 required; rate >= 0'}
        }), 400
    
    # Monthly interest rate: annual % / 12 / 100
    r = annual_rate / (12 * 100)
    
    # EMI formula: P × r × (1+r)^n / ((1+r)^n - 1)
    numerator = principal * r * (1 + r) ** tenure_months
    denominator = (1 + r) ** tenure_months - 1
    
    if denominator == 0:
        return jsonify({
            'success': False,
            'error': {'code': 'ERR_CALCULATION', 'message': 'Cannot calculate EMI with zero denominator'}
        }), 500
    
    emi = round(numerator / denominator, 2)  # round to 2 decimal places (paise)
    total_payable = round(emi * tenure_months, 2)
    total_interest = round(total_payable - principal, 2)
    
    return jsonify({
        'success': True,
        'data': {
            'principal': principal,
            'annual_rate': annual_rate,
            'monthly_rate': round(r * 100, 4),
            'tenure_months': tenure_months,
            'emi': emi,
            'total_payable': total_payable,
            'total_interest': total_interest
        },
        'message': 'EMI calculated successfully'
    })