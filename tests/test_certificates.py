"""The packaged app must still find root certificates for HTTPS (update check)."""
import ssl
from types import SimpleNamespace

import certifi
import pytest

from simplelog.core.certificates import ensure_ca_bundle


def _openssl_finds(monkeypatch, cafile):
    monkeypatch.setattr(ssl, "get_default_verify_paths", lambda: SimpleNamespace(cafile=cafile))


@pytest.fixture(autouse=True)
def _no_cert_env(monkeypatch):
    # setenv first so that monkeypatch also removes a value the test itself creates
    monkeypatch.setenv("SSL_CERT_FILE", "")


def test_uses_certifi_when_openssl_has_no_certificates(monkeypatch):
    import os

    _openssl_finds(monkeypatch, None)
    ensure_ca_bundle()
    assert os.environ["SSL_CERT_FILE"] == certifi.where()


def test_keeps_the_certificates_openssl_finds(monkeypatch):
    import os

    _openssl_finds(monkeypatch, "/etc/ssl/cert.pem")
    ensure_ca_bundle()
    assert not os.environ["SSL_CERT_FILE"]


def test_keeps_the_users_own_certificate_file(monkeypatch):
    import os

    _openssl_finds(monkeypatch, None)
    monkeypatch.setenv("SSL_CERT_FILE", "/company/ca.pem")
    ensure_ca_bundle()
    assert os.environ["SSL_CERT_FILE"] == "/company/ca.pem"
