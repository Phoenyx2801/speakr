from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from flask_bcrypt import Bcrypt
from flask_wtf.csrf import CSRFProtect
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address

# Centralized Flask extensions. These are initialized without an app
# and bound inside the application setup to avoid circular imports.

db = SQLAlchemy()
login_manager = LoginManager()
bcrypt = Bcrypt()
csrf = CSRFProtect()

# Default limits preserved from current configuration
limiter = Limiter(
    get_remote_address,
    app=None,
    default_limits=["5000 per day", "1000 per hour"],
)


