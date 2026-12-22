# awesome-augmented-reality

**Developer preview · MIT**

## Purpose

Check required WebXR features against one device capability set. This compact, original exercise turns the curated reading list into a reproducible decision or invariant.

## Official reading path

- [WebXR Device API](https://www.w3.org/TR/webxr/)
- [Immersive Web publications](https://www.w3.org/groups/wg/immersive-web/publications/)
- [Spatial tracking explainer](https://immersive-web.github.io/webxr/spatial-tracking-explainer.html)

## Reproduce

Prerequisites: Python 3.12 or later.

Run:

```sh
python -m unittest -v
```

The tests use small synthetic inputs, require no credentials, and make no network calls.

## Example

Run the commands above to verify the documented invariant. Change one synthetic input, rerun the checks, and compare the resulting decision without modifying source links.

## Limitations

This is an offline capability-set exercise. It does not request permissions, start a session, access sensors, or assess comfort and safety.

## Project documents

[Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT License](LICENSE)

