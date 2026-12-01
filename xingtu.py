"""Command-line examples for the JustOneAPI Douyin Xingtu API."""

import argparse
import json
import os
import sys
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import HTTPRedirectHandler, build_opener


BASE_URL = "https://api.justoneapi.com"
ENDPOINTS = {
    "search": ("/api/douyin-xingtu/gw/api/gsearch/search_for_author_square/v1", "keyword"),
    "detail": ("/api/douyin-xingtu/gw/api/author/get_author_base_info/v1", "oAuthorId"),
}


class NoRedirect(HTTPRedirectHandler):
    """Keep query credentials on the original API request."""

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


open_request = build_opener(NoRedirect()).open


def request(action, value, token, *, page=None, opener=None):
    """Send one GET request and return the complete successful JSON response."""
    if action not in ENDPOINTS:
        raise ValueError("Unknown action.")
    if not isinstance(token, str) or not token.strip():
        raise ValueError("Set JUSTONEAPI_TOKEN before making a request.")
    if not isinstance(value, str) or not value.strip():
        raise ValueError("Provide a search keyword or Xingtu author ID.")

    path, key = ENDPOINTS[action]
    params = {"token": token, key: value}
    if page is not None:
        if action != "search":
            raise ValueError("Creator details do not accept a page.")
        if type(page) is not int or not 1 <= page <= 2_147_483_647:
            raise ValueError("Page must be a positive 32-bit integer.")
        params["page"] = page

    url = BASE_URL + path + "?" + urlencode(params)
    opener = open_request if opener is None else opener
    try:
        with opener(url, timeout=120) as response:
            result = json.load(response)
    except HTTPError as exc:
        raise RuntimeError(f"HTTP {exc.code}. Check the endpoint and account access.") from None
    except (URLError, TimeoutError, OSError):
        raise RuntimeError("Network request failed. Check connectivity before trying again.") from None
    except ValueError:
        raise RuntimeError("The API returned invalid JSON.") from None

    if not isinstance(result, dict) or type(result.get("code")) is not int:
        raise RuntimeError("The API returned an unexpected response.")
    if result["code"] != 0:
        raise RuntimeError(f"API returned error code {result['code']}.") from None
    return result


def main(argv=None):
    parser = argparse.ArgumentParser(description="JustOneAPI Douyin Xingtu examples")
    actions = parser.add_subparsers(dest="action", required=True)

    search = actions.add_parser("search", help="Search for creators by nickname keyword")
    search.add_argument("value", metavar="keyword")
    search.add_argument("--page", type=int, default=1)

    detail = actions.add_parser("detail", help="Read a creator's profile by author ID")
    detail.add_argument("value", metavar="author_id")

    args = parser.parse_args(argv)
    try:
        result = request(
            args.action, args.value, os.environ.get("JUSTONEAPI_TOKEN", ""),
            page=getattr(args, "page", None),
        )
    except (ValueError, RuntimeError) as exc:
        print(str(exc), file=sys.stderr)
        return 1
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
