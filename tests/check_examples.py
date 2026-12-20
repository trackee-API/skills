"""Check documented requests against a local Trackee export without making calls."""

import json
import re
import shlex
import sys
from pathlib import Path
from urllib.parse import parse_qs, urlsplit


def check(command, paths):
    args = shlex.split(command)
    method = args[args.index("-X") + 1].lower() if "-X" in args else "get"
    url = urlsplit(next(arg for arg in args if arg.startswith("https://")))
    assert (
        url.hostname == "api.trackee.dev" and "x-access-key: $TRACKEE_API_KEY" in args
    )
    route = next(
        path
        for path in paths
        if re.fullmatch(path.rstrip("/").replace("{id}", "[^/]+"), url.path.rstrip("/"))
    )
    operation = paths[route][method]
    assert parse_qs(url.query).keys() <= {
        p["name"] for p in operation.get("parameters", []) if p["in"] == "query"
    }
    if "requestBody" in operation:
        body = json.loads(args[args.index("-d") + 1])
        schema = operation["requestBody"]["content"]["application/json"]["schema"]
        fields = schema["properties"]
        assert set(schema.get("required", [])) <= body.keys() <= fields.keys()
        for name, value in body.items():
            field = fields[name]
            if "enum" in field:
                assert value in field["enum"]
            if "enum" in field.get("items", {}):
                assert set(value) <= set(field["items"]["enum"])


if __name__ == "__main__":
    spec = json.loads(Path(sys.argv[1]).read_text())
    total = 0
    for file in [Path("README.md"), *Path("skills").glob("*/SKILL.md")]:
        text = file.read_text().replace("\\\n", " ")
        for block in re.findall(r"```bash\n(.*?)```", text, re.DOTALL):
            for command in re.findall(
                r"^ *curl .*?(?=^ *curl |\Z)", block, re.MULTILINE | re.DOTALL
            ):
                check(command, spec["paths"])
                total += 1
    assert total > 0
    print(f"Validated {total} curl examples")
