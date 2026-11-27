from django.utils.csp import CSP

SECURE_CSP: dict[str, list[str | CSP]] = {
    'default-src': [CSP.NONE],
    'script-src': [CSP.SELF, CSP.NONCE],
    'style-src': [CSP.SELF, CSP.NONCE],
    'img-src': [CSP.SELF],
    'font-src': [CSP.SELF],
    'connect-src': [],
}
