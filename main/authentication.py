"""Authentication classes shared by every API view."""
from rest_framework import exceptions, status
from rest_framework.authentication import SessionAuthentication, TokenAuthentication


class InvalidToken(exceptions.APIException):
    """An unknown or revoked token: always HTTP 401."""

    status_code = status.HTTP_401_UNAUTHORIZED
    default_detail = "Invalid token."
    default_code = "invalid_token"


class ApiTokenAuthentication(TokenAuthentication):
    """TokenAuthentication that answers 401 (not 403) for a bad token.

    Session authentication is listed first and has no WWW-Authenticate header,
    so DRF would otherwise turn a failed token into 403. Anonymous requests
    are unaffected and still get 403.
    """

    def authenticate_credentials(self, key):
        try:
            return super().authenticate_credentials(key)
        except exceptions.AuthenticationFailed as exc:
            raise InvalidToken(exc.detail) from exc


API_AUTHENTICATION_CLASSES = [SessionAuthentication, ApiTokenAuthentication]