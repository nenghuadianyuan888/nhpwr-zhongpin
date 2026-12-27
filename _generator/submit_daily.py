# -*- coding: utf-8 -*-
"""Submit the URLs of today's newly published articles to IndexNow and (optionally) Bing Webmaster."""
import os, sys, json, time, urllib.request, urllib.error, urllib.parse

INDEXNOW_KEY = '5adbe6984ff14f890d306a910093b863f4a22c9450a6ce3f8d325b631643bdcc'

def post_json(url, payload, timeout=60):
    data = json.dumps(payload, ensure_ascii=False).encode('utf-8')
    last = None
    for i in range(4):
        try:
            req = urllib.request.Request(url, data=data, method='POST', headers={'Content-Type': 'application/json; charset=utf-8'})
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return r.status, r.read().decode('utf-8', 'ignore')[:300]
        except urllib.error.HTTPError as e:
            last = (e.code, e.read().decode('utf-8', 'ignore')[:300])
            if e.code < 500 and e.code != 429:
                return last
        except Exception as e:
            last = ('err', '%s: %s' % (type(e).__name__, e))
        time.sleep(2 + 2 * i)
    return last

def main():
    f = sys.argv[1]
    urls = [x.strip() for x in open(f, encoding='utf-8') if x.strip()]
    if not urls:
        print('No new URLs to submit'); return 0
    host = urllib.parse.urlparse(urls[0]).netloc
    code, body = post_json('https://api.indexnow.org/indexnow', {
        'host': host, 'key': INDEXNOW_KEY,
        'keyLocation': 'https://%s/%s.txt' % (host, INDEXNOW_KEY), 'urlList': urls})
    print('[IndexNow] %s URLs=%d -> %s %s' % (host, len(urls), code, body.replace('\n', ' ')[:160]))
    bing_key = os.environ.get('BING_API_KEY', '').strip()
    if bing_key:
        code, body = post_json('https://ssl.bing.com/webmaster/api.svc/json/SubmitUrlBatch?apikey=%s' % urllib.parse.quote(bing_key), {
            'siteUrl': 'https://%s/' % host, 'urlList': urls})
        print('[Bing] %s URLs=%d -> %s %s' % (host, len(urls), code, body.replace('\n', ' ')[:160]))
    else:
        print('[Bing] BING_API_KEY not configured — IndexNow already notifies Bing.')
    return 0

if __name__ == '__main__':
    sys.exit(main())
