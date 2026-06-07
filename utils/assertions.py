from requests import Response


def assert_status(response: Response, expected: int) -> None:
    assert response.status_code == expected, (
        f"Expected HTTP {expected}, got {response.status_code}. Body: {response.text}"
    )


def assert_json_keys(response: Response, *keys: str) -> None:
    body = response.json()
    missing = [k for k in keys if k not in body]
    assert not missing, f"Response missing keys {missing}. Body: {body}"


def assert_json_value(response: Response, key: str, expected) -> None:
    actual = response.json().get(key)
    assert actual == expected, f"Expected body['{key}']={expected!r}, got {actual!r}"


def assert_response_time(response: Response, max_ms: int = 2000) -> None:
    elapsed = response.elapsed.total_seconds() * 1000
    assert elapsed < max_ms, f"Response took {elapsed:.0f}ms, threshold is {max_ms}ms"
