"""Root certificates for HTTPS in the packaged app."""
import os
import ssl

import certifi


def ensure_ca_bundle() -> None:
    """Point OpenSSL at certifi's certificates when it finds none of its own.

    A frozen build looks for them where the *build* machine's Python kept them, a path the
    user's computer does not have, so every HTTPS request would fail. A `SSL_CERT_FILE`
    already set, or a certificate file OpenSSL does find, is left alone.
    """
    if os.environ.get("SSL_CERT_FILE") or ssl.get_default_verify_paths().cafile:
        return
    os.environ["SSL_CERT_FILE"] = certifi.where()
