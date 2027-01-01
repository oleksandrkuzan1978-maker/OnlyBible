import pytest
from django.urls import reverse
from django.contrib.auth import get_user_model


User = get_user_model()

pytestmark = pytest.mark.django_db

def test_registration_page(client):
    response = client.get(reverse('users:register'))
    assert response.status_code == 200

def test_user_registration(client):
    response = client.post(reverse('users:register'), {
        'username': 'Alexandr',
        'email': ' NewUser@Example.com ',
        'password1': 'TestPassword_78!',
        'password2': 'TestPassword_78!',
    })
    assert response.status_code == 302

    user = User.objects.get(email="newuser@example.com")
    assert user.check_password('TestPassword_78!')
    assert user.username == 'Alexandr'
    assert user.is_staff is False
    assert user.is_superuser is False

    assert response.url == reverse("users:login")


def test_registration_with_same_username(client):
    User.objects.create_user(
        email="first@example.com",
        username="Alexandr",
        password="TestPassword_78!",
    )
    response = client.post(reverse('users:register'),
                           {
                               "username": "Alexandr",
                               "email": "second@example.com",
                               "password1": "TestPassword_78!",
                               "password2": "TestPassword_78!",
                           })
    assert response.status_code == 302
    assert User.objects.filter(username="Alexandr").count() == 2


def test_registration_with_duplicate_email(client):
    User.objects.create_user(
        email="user@example.com",
        username="Александр",
        password="TestPassword_78!",
    )
    response = client.post(
        reverse("users:register"),
        {
            "username": "Андрей",
            "email": "USER@EXAMPLE.COM",
            "password1": "TestPassword_78!",
            "password2": "TestPassword_78!",
        },
    )
    assert response.status_code == 200
    assert "email" in response.context["form"].errors
    assert User.objects.count() == 1


def test_login(client):
    User.objects.create_user(
        email="user@example.com",
        username="Alexandr",
        password="TestPassword_78!",
    )
    responses = client.post(
        reverse("users:login"),
        {
            "username": "USER@EXAMPLE.COM",
            "password": "TestPassword_78!",
        },
    )
    assert responses.status_code == 302
    assert responses.url == reverse("users:profile")
    assert "_auth_user_id" in client.session


def test_profile_requires_authentication(client):
    response = client.get(reverse("users:profile"))
    assert response.status_code == 302
    assert response.url == reverse("users:login") + "?next=" + reverse("users:profile")


def text_authenticated_user_profile(client):
    user = User.objects.create_user(
        email="user@example.com",
        username="Alexandr",
        password="TestPassword_78!",
    )
    client.force_login(user)
    response = client.get(reverse("users:profile"))
    assert response.status_code == 200
    assert response.context["user"] == user


def test_profile_update(client):
    user=User.objects.create_user(
        email="user@example.com",
        username="Alexandr",
        password="TestPassword_78!",
    )
    client.force_login(user)
    response = client.post(
        reverse("users:profile"),
        {
            "username": "Олександр",
            "email": "changed@example.com",
            "is_superuser": True,
        }
    )
    assert response.status_code == 302

    user.refresh_from_db()

    assert user.username == "Олександр"
    assert user.email == "user@example.com"
    assert user.is_superuser is False


def test_logout(client):
    user = User.objects.create_user(
        email="user@example.com",
        username="Alexandr",
        password="TestPassword_78!",
    )

    client.force_login(user)

    response = client.post(
        reverse("users:logout")
    )

    assert response.status_code == 302
    assert response.url == reverse("users:login")
    assert "_auth_user_id" not in client.session