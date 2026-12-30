from django.contrib.auth.models import BaseUserManager
from django.utils.translation import gettext_lazy as _

class UserManager(BaseUserManager):
    """Custom manager for the email-based User model."""

    use_in_migrations = True

    def get_by_natural_key(self, email):
        return self.get(email=email.strip().lower())

    def create_user(self, email, password=None, **extra_fields):
        """Create and save a regular user."""
        if not email or not email.strip():
            raise ValueError(_("Users must have an email address."))

        username = (extra_fields.get("username") or "").strip()

        if not username:
            raise ValueError(_("Users must have a username."))

        extra_fields["username"] = username

        email = self.normalize_email(email).lower()
        extra_fields.setdefault("is_staff", False)
        extra_fields.setdefault("is_superuser", False)
        user = self.model(email=email, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, password=None, **extra_fields):
        """Create and save a superuser."""
        for field in ("is_staff", "is_superuser", "is_active"):
            value = extra_fields.setdefault(field, True)
            if value is not True:
                raise ValueError(_(f"Superuser must have {field} set to True."))
        return self.create_user(email, password, **extra_fields)

