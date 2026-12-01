import io
import json
import unittest
from unittest.mock import Mock
from urllib.error import HTTPError
from urllib.parse import parse_qs, urlsplit

from xingtu import request


class XingtuRequestTests(unittest.TestCase):
    def test_search_encodes_keyword_page_and_token(self):
        response = {"code": 0, "data": {}}
        opener = Mock(return_value=io.BytesIO(json.dumps(response).encode()))
        self.assertEqual(request("search", "护肤 & 生活", "test+token", page=2, opener=opener), response)
        opener.assert_called_once()
        url = urlsplit(opener.call_args.args[0])
        self.assertEqual((url.scheme, url.netloc), ("https", "api.justoneapi.com"))
        self.assertEqual(url.path, "/api/douyin-xingtu/gw/api/gsearch/search_for_author_square/v1")
        self.assertEqual(parse_qs(url.query), {
            "keyword": ["护肤 & 生活"], "page": ["2"], "token": ["test+token"],
        })

    def test_detail_keeps_author_id_in_query_as_a_string(self):
        opener = Mock(return_value=io.BytesIO(b'{"code": 0, "data": null}'))
        request("detail", "001234567890123456", "test", opener=opener)
        url = urlsplit(opener.call_args.args[0])
        self.assertEqual(url.path, "/api/douyin-xingtu/gw/api/author/get_author_base_info/v1")
        self.assertEqual(parse_qs(url.query), {"oAuthorId": ["001234567890123456"], "token": ["test"]})

    def test_invalid_page_does_not_send_request(self):
        opener = Mock()
        for action, page in (("search", 0), ("search", True), ("detail", 2)):
            with self.subTest(action=action, page=page), self.assertRaises(ValueError):
                request(action, "example", "test", page=page, opener=opener)
        opener.assert_not_called()

    def test_http_error_excludes_url_and_token(self):
        opener = Mock(side_effect=HTTPError("https://example.com/?token=test-secret", 403, "", {}, None))
        with self.assertRaisesRegex(RuntimeError, r"^HTTP 403\. Check the endpoint and account access\.$"):
            request("detail", "example", "test-secret", opener=opener)
        opener.assert_called_once()

    def test_api_failure_reports_only_error_code(self):
        opener = Mock(return_value=io.BytesIO(b'{"code": 301, "message": "token=test-secret"}'))
        with self.assertRaisesRegex(RuntimeError, r"^API returned error code 301\.$"):
            request("detail", "example", "test-secret", opener=opener)
