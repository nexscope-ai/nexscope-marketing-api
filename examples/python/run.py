"""Preview one of the included examples. Only --send makes a network request."""
import argparse
import json
import os
from pathlib import Path
import sys
import urllib.error
import urllib.request

ROOT = Path(__file__).resolve().parents[2]


def example(slug):
    bodies = json.loads((ROOT / "examples/requests.json").read_text(encoding="utf-8"))
    catalog = json.loads((ROOT / "catalog.json").read_text(encoding="utf-8"))
    if slug not in bodies:
        raise SystemExit("Choose an example from examples/requests.json")
    path = catalog["operations"][slug]["path"]
    if not path.startswith("/") or any(c in path for c in "\r\n?#"):
        raise SystemExit("Invalid endpoint path")
    return {"url": "https://api.nexscope.ai" + path, "body": bodies[slug]}


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("slug")
    parser.add_argument("--send", action="store_true", help="Send one billable request")
    args = parser.parse_args()
    request = example(args.slug)
    if not args.send:
        print(json.dumps(request, indent=2))
        return
    key = os.environ.get("NEXSCOPE_API_KEY", "").strip()
    if not key:
        sys.exit("Set NEXSCOPE_API_KEY before sending.")
    req = urllib.request.Request(request["url"], method="POST",
        data=json.dumps(request["body"]).encode(),
        headers={"Content-Type": "application/json", "Authorization": "Bearer " + key})
    try:
        with urllib.request.build_opener(NoRedirect()).open(req, timeout=60) as res:
            result = json.load(res)
    except urllib.error.HTTPError as exc:
        sys.exit(f"HTTP {exc.code}. Check your request and account before retrying.")
    except (OSError, ValueError):
        sys.exit("No valid JSON response. Check usage before retrying.")
    print(json.dumps(result, indent=2))
    if isinstance(result, dict) and result.get("code", 0) != 0:
        sys.exit(1)


if __name__ == "__main__":
    main()
