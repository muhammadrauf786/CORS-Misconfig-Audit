# CORS Misconfig Audit: Reflected Origin Checker

A small Python checker that sends one GET request with a test Origin header, reads Access-Control-Allow-Origin and Access-Control-Allow-Credentials, and labels reflected origins and wildcard with credentials as high risk. Test only endpoints you own or are authorised to test.

Full write-up: https://muhammadrauf.com/cors-misconfiguration-audit-python-reflected-origin/

## Honest scope, read first

Verified on 2026-12-27 against a local test server: two exact comparisons decide the verdict. Header names are read case sensitively, so lowercase access-control-allow-origin reflection with credentials is reported as no CORS headers. Duplicate headers collapse to the last value. Only one origin is sent per run, null, lookalike, subdomain, and plain HTTP origins are not tested by default. No preflight is sent, so allow methods, allow headers, and max age are invisible, and Vary Origin is never checked. Wildcard with credentials is labelled high risk although browsers reject that pair for credentialed reads, and reflection without credentials gets the same label as reflection with credentials. Redirects are followed silently, status codes are not reported, a URL without a scheme crashes, high risk findings exit zero, and banner lines print before JSON. URL, origin, and header values reach the model prompt verbatim. Live model behaviour was not verified; fake replies forced empty choices and empty content.

## Features

- Single origin GET probe with configurable test origin
- Reflected origin and wildcard with credentials detection
- Optional model risk paragraph when an allow origin value is present
- JSON report after console banners
- One unit test for invalid URL handling

## Installation

```bash
git clone https://github.com/muhammadrauf786/CORS-Misconfig-Audit.git
cd CORS-Misconfig-Audit
pip install -r requirements.txt
python src/cors_auditor.py --url "https://api.example.com/data"
python src/cors_auditor.py --url "https://api.example.com/data" --origin null
```

Python 3.9 or newer. Set OPENAI_API_KEY only if you accept the prompt behaviour above.

## Secure policy reminder

1. Exact origin allowlist, scheme and host and port, no substring matching.
2. Reflect only listed origins, send Vary Origin.
3. Credentials true only for listed origins that need cookies.
4. Never trust null on authenticated endpoints.
5. Wildcard only for public identical responses, never beside credentials.
6. Test hostile origins in CI and fail on reflection with credentials.

## Testing

```bash
python -m unittest discover -s tests -v
```

One test passes. Local probes on 2026-12-27 verified reflection with and without credentials, wildcard pairs, lowercase headers missed, duplicates collapsed, null only when passed explicitly, redirect and 404 graded without status, preflight only policy missed, no scheme traceback, findings exiting zero, and planted text reaching the model prompt verbatim.

## Limitations

- One origin, one GET, no preflight, no Vary check
- Case sensitive header lookup, duplicate headers collapsed
- Severity merges exploitable and browser rejected combinations
- Findings exit zero, banners before JSON, no status or final address
- Model paragraph is not a deterministic verdict

## Contributing

See CONTRIBUTING.md. Deterministic rules, hostile origin set, and case insensitive headers come before new features. Test only systems you own or are authorised to test.

## License

MIT License. See the `LICENSE` file for details. Copyright holder Shahzad Sial as stated in that file.

Maintainer: Muhammad Rauf. Related AI automation work: https://muhammadrauf.com/ai-solutions/
