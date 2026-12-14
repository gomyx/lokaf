# lokaf

lokaf: point it at your URLs, get a list of fragment drop findings, nothing more.

lokaf - fragment drop for URLs, in Python

## More docs

- [Usage](./USAGE.md)
- [Design](./DESIGN.md)

## Running it

```sh
python -m lokaf sample.url
```

From code:

```python
from main import run

code = run(["--fail-fast", "sample.url"])
raise SystemExit(code)
```

Exit codes: 0 clean, 1 findings, 2 unreadable input.

## Motivation

The short version: internationalized domain names are compared in punycode form. Also, default ports (80, 443) are usually dropped in canonical form.

## Getting it

```sh
pip install git+https://github.com/gomyx/lokaf
```

Single file, standard library only. Works on Python 3.10 or newer.

## What it catches

- A path of /a/../b normalizes to /b, which some proxies skip.
- Query parameter order is not significant to most servers but breaks naive caching.
- Percent-encoding is case-insensitive in hex digits but many tools compare bytes.
- The WHATWG URL standard and RFC 3986 parse some inputs differently.

## Flags

| Option | Effect |
|---|---|
| `--limit N` | inspect at most N URLs |
| `--fail-fast` | stop at the first finding |
| `--write` | save a repaired copy as <input>.fixed |
| `--format ndjson` | one JSON object per finding |
| `--silent` | suppress output; rely on the exit code |

## Known gaps

Malformed URLs are flagged, not repaired.

## Questions

**Does it work in pipelines?**
That is the main use. Check the exit code, or parse the ndjson.

**Will it modify my URLs?**
No. `--write` creates a separate file and leaves the original alone.

**How big can inputs be?**
Inputs are processed URL by URL, so size is bounded by disk, not memory.


## Helping out

Bug reports with a tiny reproducing URL get fixed first.

## Notes on URLs

Internationalized domain names are compared in punycode form. Default ports (80, 443) are usually dropped in canonical form. A path of /a/../b normalizes to /b, which some proxies skip. Query parameter order is not significant to most servers but breaks naive caching. Percent-encoding is case-insensitive in hex digits but many tools compare bytes. The WHATWG URL standard and RFC 3986 parse some inputs differently.

## Sample output

```
lokaf [pass] URL #1: internationalized domain names are compared in punycode form
lokaf [repair] URL #2: default ports (80, 443) are usually dropped in canonical for
lokaf [note] URL #3: a path of /a/../b normalizes to /b, which some proxies skip
lokaf [repair] URL #4: query parameter order is not significant to most servers but
lokaf [note] URL #5: percent-encoding is case-insensitive in hex digits but many 
lokaf [repair] URL #6: the WHATWG URL standard and RFC 3986 parse some inputs diffe
```

## Tests

Each rule has a fixture under tests/ and an expected report; the runner diffs them exactly. A fixed bug gets a new fixture.

## Choices made

Strict by default, with flags to loosen. Output is ordered and reproducible. Findings go to stdout, diagnostics to stderr.

## History

- main: work in progress.
