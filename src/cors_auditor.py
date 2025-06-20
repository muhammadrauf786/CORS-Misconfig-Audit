import argparse
import json
import os
import sys
import urllib.request
from urllib.error import URLError, HTTPError

try:
    import openai
except ImportError:
    openai = None

def check_cors(url: str, test_origin: str) -> dict:
    req = urllib.request.Request(url, headers={'Origin': test_origin})
    try:
        with urllib.request.urlopen(req, timeout=5) as response:
            headers = dict(response.getheaders())
    except HTTPError as e:
        headers = dict(e.headers)
    except URLError as e:
        return {"error": str(e.reason)}
    except Exception as e:
        return {"error": str(e)}

    # Extract CORS headers
    acao = headers.get('Access-Control-Allow-Origin', None)
    acac = headers.get('Access-Control-Allow-Credentials', None)

    return {
        "tested_origin": test_origin,
        "acao": acao,
        "acac": acac
    }

def ai_cors_risk_assessment(url: str, cors_data: dict) -> str:
    if not openai:
        return "OpenAI not installed. Assessment skipped."
        
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        return "OPENAI_API_KEY not set. Assessment skipped."

    openai.api_key = api_key
    
    prompt = f"""Review the following CORS configuration test for {url}.
Tested Origin: {cors_data['tested_origin']}
Access-Control-Allow-Origin: {cors_data['acao']}
Access-Control-Allow-Credentials: {cors_data['acac']}

Does this configuration represent a security risk? (e.g. reflecting arbitrary origins with credentials enabled, or using a wildcard with credentials).
Provide a 2-3 sentence risk assessment and mitigation advice.
"""
    
    try:
        completion = openai.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a Web Application Security Expert."},
                {"role": "user", "content": prompt}
            ],
            max_tokens=100
        )
        return completion.choices[0].message.content.strip()
    except Exception as e:
        return f"AI Error: {str(e)}"

def main():
    parser = argparse.ArgumentParser(description="Smart CORS Policy Auditor")
    parser.add_argument("--url", type=str, required=True, help="Target URL to test")
    parser.add_argument("--origin", type=str, default="https://evil.com", help="Mock origin to send")
    args = parser.parse_args()

    print(f"[*] Testing CORS Policy on {args.url} with Origin: {args.origin}\n")
    
    cors_result = check_cors(args.url, args.origin)
    
    if "error" in cors_result:
        print(f"[!] Connection Error: {cors_result['error']}")
        sys.exit(1)

    print(f"Access-Control-Allow-Origin: {cors_result['acao']}")
    print(f"Access-Control-Allow-Credentials: {cors_result['acac']}\n")
    
    if cors_result['acao'] == args.origin or (cors_result['acao'] == '*' and cors_result['acac'] == 'true'):
        print("[!] High-risk CORS configuration detected. Requesting AI Assessment...")
        assessment = ai_cors_risk_assessment(args.url, cors_result)
    elif cors_result['acao']:
        print("[+] CORS is configured, requesting AI assessment for context...")
        assessment = ai_cors_risk_assessment(args.url, cors_result)
    else:
        print("[+] No CORS headers detected or Origin was rejected securely.")
        assessment = "No vulnerable CORS headers detected for the tested origin."

    report = {
        "url": args.url,
        "test_results": cors_result,
        "ai_risk_assessment": assessment
    }

    print("\n--- CORS Audit Report ---")
    print(json.dumps(report, indent=2))

if __name__ == "__main__":
    main()
