# Smart CORS Policy Auditor

![License](https://img.shields.io/badge/license-MIT-blue.svg)

## Description
The Smart CORS Policy Auditor sends mock `Origin` HTTP headers (like `https://evil.com`) to a given URL to check for overly permissive Cross-Origin Resource Sharing (CORS) configurations. It extracts the `Access-Control-Allow-Origin` and `Access-Control-Allow-Credentials` headers and passes them to OpenAI to generate an actionable security risk report.

## Features
- **Origin Probing:** Sends test Origins to see if the server reflects them.
- **Header Parsing:** Checks for wildcards (`*`) combined with credentials (`true`).
- **AI Risk Assessment:** Plain-English explanation of the security risk posed by the configuration.

## Setup
1. `pip install -r requirements.txt`
2. Set your `OPENAI_API_KEY` in your environment.

## Usage
Run the auditor against an endpoint:
```bash
python src/cors_auditor.py --url "https://api.example.com/data"
```
