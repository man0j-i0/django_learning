from .base import * #noqa
from .base import env

# SECURITY WARNING: keep the secret key used in production secret!
SECRET_KEY = env(
    "DJANGO_SECRET_KEY",
    default = "i_eqAgkLKGdOA1cJqWFQzQX-bk30Khb6HbhcB1qDNb9l2E7_1p8"
)


# SECURITY WARNING: don't run with debug turned on in production!
DEBUG = True

CSRF_TRUSTED_ORIGINS = ["http://localhost:8080"]
ALLOWED_HOSTS = []