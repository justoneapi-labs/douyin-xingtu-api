# Douyin Xingtu API Examples

[简体中文](README.md)

Use the JustOneAPI client examples to search Douyin Creator Marketplace (Xingtu) creators by nickname keyword and look up a creator profile by author ID. The examples use the Python standard library and can help you build creator shortlists and review creator profiles.

You need Python 3.10+, a JustOneAPI token, and access to the endpoints. Running an example calls JustOneAPI. See your account dashboard for charges.

## Quick start

```bash
git clone https://github.com/justoneapi-labs/douyin-xingtu-api.git
cd douyin-xingtu-api
export JUSTONEAPI_TOKEN='YOUR_TOKEN'

python3 xingtu.py search '护肤' --page 1
python3 xingtu.py search '护肤' --page 2
python3 xingtu.py detail 'YOUR_XINGTU_AUTHOR_ID'
```

Use a known Xingtu author ID for a profile lookup. Each command sends one GET request and prints the full JSON response to standard output on success. Failures return a nonzero exit code. Keep your token local.

## API reference

| Command | GET path | Query parameters besides `token` | Docs |
|---|---|---|---|
| `search` | `/api/douyin-xingtu/gw/api/gsearch/search_for_author_square/v1` | `keyword`, `page` | [Creator Search V1](https://docs.justoneapi.com/en/api/douyin-creator-marketplace-xingtu/creator-search-v1) |
| `detail` | `/api/douyin-xingtu/gw/api/author/get_author_base_info/v1` | `oAuthorId` | [Creator Profile V1](https://docs.justoneapi.com/en/api/douyin-creator-marketplace-xingtu/creator-profile-v1) |

## Offline tests

```bash
python3 -m unittest -v
```

Tests use simulated responses to check query parameters and error handling without a token.

[Xingtu API directory](https://docs.justoneapi.com/en/api/douyin-creator-marketplace-xingtu/) · [MIT License](LICENSE)
