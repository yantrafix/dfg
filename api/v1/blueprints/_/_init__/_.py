# DFG DEEP FINANCE GROUP - API Blueprints Package


# Import all blueprints for package registration
from .auth_bp import auth_bp
from .users_bp import users_bp
from .accounts_bp import accounts_bp
from .transactions_bp import transactions_bp
from .ledger_bp import ledger_bp
from .properties_bp import properties_bp
from .rental_units_bp import rental_units_bp
from .tenants_bp import tenants_bp
from .leases_bp import leases_bp
from .rent_bp import rent_bp
from .loans_bp import loans_bp
from .interest_bp import interest_bp
from .contacts_bp import contacts_bp
from .settlements_bp import settlements_bp
from .expenses_bp import expenses_bp
from .budgets_bp import budgets_bp
from .assets_bp import assets_bp
from .liabilities_bp import liabilities_bp
from .calculators_bp import calculators_bp

# Import all blueprints for easy registration
from . import auth_bp, users_bp, accounts_bp, transactions_bp, ledger_bp
from . import properties_bp, rental_units_bp, tenants_bp, leases_bp
from . import rent_bp, loans_bp, interest_bp, contacts_bp, settlements_bp
from . import expenses_bp, budgets_bp, assets_bp, liabilities_bp
from . import calculators_bp

