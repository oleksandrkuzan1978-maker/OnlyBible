import pytest

from django.contrib.auth import authenticate, get_user_model
# from .managers.UserManager import create_user

User = get_user_model()

pytestmark = pytest.mark.django_db


def test_create_user():
    user = User.objects.create_user(email=' TestUser@Example.com '
                                    , username=" Aleksandr "
                                    , password='TestPassword_78!')
    assert user.pk is not None
    assert user.username == 'Aleksandr'
    assert user.email == 'testuser@example.com'

    assert user.check_password('TestPassword_78!')
    assert user.password != 'TestPassword_78!'

    assert user.is_active is True
    assert user.is_staff is False
    assert user.is_superuser is False


@pytest.mark.parametrize('email', ["", "   ", None])
def test_create_user_without_email(email):
    with pytest.raises(ValueError):
        User.objects.create_user(email=email,
                                 username="Aleksandr",
                                 password='TestPassword_78!',)


@pytest.mark.parametrize("username", ["", "   ", None])
def test_create_without_username(username):
    with pytest.raises(ValueError):
        User.objects.create_user(email="user@example.com",
                                 username=username,
                                 password='TestPassword_78!',)


def test_create_superuser():
    user = User.objects.create_superuser(
        email="admin@example.com",
        username="Administrator",
        password="TestPassword_78!",
    )
    assert user.is_superuser is True
    assert user.is_staff is True
    assert user.is_active is True
    assert user.check_password('TestPassword_78!')


def test_superuser_without_staff_permission():
    with pytest.raises(ValueError):
        User.objects.create_superuser(
            email="admin@example.com",
            username="Administrator",
            password="TestPassword_78!",
            is_staff=False,
        )

def test_superuser_without_superuser_permission():
    with pytest.raises(ValueError):
        User.objects.create_superuser(
            email="admin@example.com",
            username="Administrator",
            password="TestPassword_78!",
            is_superuser=False,
        )


def test_user_without_password():
    user = User.objects.create_user(
        email="user@example.com",
        username="Alexandr",
    )
    assert user.has_usable_password() is False

def test_authentication_by_email():
    user = User.objects.create_user(
        email="user@example.com",
        username="Alexandr",
        password="TestPassword_78!",
    )
    authenticated_user = authenticate(
        email="USER@EXAMPLE.COM",
        password="TestPassword_78!",
    )
    assert authenticated_user == user


def test_authentication_with_wrong_password():
    User.objects.create_user(
        email="user@example.com",
        username="Аlexandr",
        password="TestPassword_78!",
    )
    authenticated_user = authenticate(
        email="user@example.com",
        password="WrongPassword",
    )
    assert authenticated_user is None

