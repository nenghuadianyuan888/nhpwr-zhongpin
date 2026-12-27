#!/usr/bin/env python3
"""Exchange a GitHub Actions OIDC token for the Cloudflare deploy credential.

The credential itself is held by the nhpwr-gh-token-broker Cloudflare Worker;
the Worker only releases it to this repository's daily-publish workflow on main.
"""
import json, os, sys, urllib.error, urllib.request

BROKER = 'https://gh-auth.nhpwr.com/'
AUDIENCE = 'nhpwr-pages-bot'
HEADERS = {
    'User-Agent': 'nhpwr-daily-publish-bot/1.0 (+https://bianpin.nhpwr.com)',
    'Accept': 'application/json',
}


def fetch(url, headers):
    req = urllib.request.Request(url, headers={**HEADERS, **headers})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.read().decode()
    except urllib.error.HTTPError as e:
        body = e.read().decode(errors='replace')[:400]
        raise SystemExit(f'HTTP {e.code} from {url.split("?")[0]}: {body}')
    except Exception as e:
        raise SystemExit(f'Request error for {url.split("?")[0]}: {e!r}')


def main():
    url = os.environ.get('ACTIONS_ID_TOKEN_REQUEST_URL', '')
    tok = os.environ.get('ACTIONS_ID_TOKEN_REQUEST_TOKEN', '')
    if not url or not tok:
        raise SystemExit('missing ACTIONS_ID_TOKEN_REQUEST_URL / TOKEN (needs permissions: id-token: write)')
    sep = '&' if '?' in url else '?'
    oidc = json.loads(fetch(url + sep + 'audience=' + AUDIENCE, {'Authorization': 'bearer ' + tok}))['value']
    resp = fetch(BROKER, {'Authorization': 'Bearer ' + oidc})
    try:
        data = json.loads(resp)
    except Exception:
        raise SystemExit('broker returned non-JSON: ' + resp[:300])
    if 'token' not in data:
        raise SystemExit('broker error: ' + str(data)[:400])
    sys.stdout.write(data['token'].strip())


if __name__ == '__main__':
    main()
