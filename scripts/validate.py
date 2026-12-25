"""Validate the snapshot and compare the three offline client previews."""
import json
import os
from pathlib import Path
import re
import subprocess
import sys
from urllib.parse import urlsplit
from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]
os.chdir(ROOT)


def unique(pairs):
    obj = dict(pairs)
    if len(obj) != len(pairs):
        raise ValueError("Duplicate JSON key")
    return obj


def load(name):
    return json.loads(Path(name).read_text(encoding="utf-8"), object_pairs_hook=unique)


catalog = load("catalog.json")
ops = catalog["operations"]
requests = load("examples/requests.json")
docs = Path("docs/CATALOG.md").read_text(encoding="utf-8")
readme = Path("README.md").read_text(encoding="utf-8")
assert catalog["count"] == len(ops) == sum(catalog["categories"].values())
assert f"**{len(ops)}" in readme
assert len(set(row["path"] for row in ops.values())) == len(ops)
assert docs.count("https://www.nexscope.ai/api-docs/") == len(ops)
for group, count in catalog["categories"].items():
    assert sum(op["category"] == group for op in ops.values()) == count, group
for slug, op in ops.items():
    assert re.fullmatch(r"[A-Za-z0-9_-]+", slug), slug
    assert re.fullmatch(r"(/[a-zA-Z0-9._-]+)+", op["path"]), slug
    url = urlsplit(op["docs"])
    assert url.scheme == "https" and url.netloc == "www.nexscope.ai"
    assert url.path == "/api-docs/" + slug
    assert f'[{op["name"]}]({op["docs"]})' in docs, slug
    assert op["category"] in catalog["categories"]
    Draft202012Validator.check_schema(op["requestSchema"])
for target in re.findall(r'\]\(docs/CATALOG.md#([a-z0-9-]+)\)', readme):
    assert f'<a id="{target}"></a>' in docs
assert len(requests) == catalog["exampleCount"] and requests
env = {k: v for k, v in os.environ.items() if k != "NEXSCOPE_API_KEY"}
clients = [[sys.executable, "examples/python/run.py"],
           ["node", "examples/javascript/run.mjs"], ["bash", "examples/curl/run.sh"]]
for slug, body in requests.items():
    op = ops[slug]
    Draft202012Validator(op["requestSchema"]).validate(body)
    assert slug in readme
    expected = {"url": "https://api.nexscope.ai" + op["path"], "body": body}
    for cmd in clients:
        actual = subprocess.check_output(cmd + [slug], env=env, timeout=10)
        assert json.loads(actual) == expected, (slug, cmd)
for cmd in clients:
    for args in (["unknown"], [next(iter(requests)), "--send"]):
        test = subprocess.run(cmd + args, env=env, capture_output=True, timeout=10)
        assert test.returncode != 0
        if "--send" in args:
            assert b"NEXSCOPE_API_KEY" in test.stderr
print(f"Passed: {len(ops)} operations, {len(requests)} examples, {len(clients)} clients.")
