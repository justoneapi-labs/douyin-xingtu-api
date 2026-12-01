# 抖音巨量星图 API 示例

[English](README.en.md)

用 Python 标准库调用 JustOneAPI 的抖音巨量星图接口。示例包含按昵称关键词搜索达人、按星图达人 ID 查询达人详情，适合整理达人候选名单和查看创作者资料。

运行需要 Python 3.10+、JustOneAPI Token 和相应接口权限。执行命令会调用 JustOneAPI，费用以账户控制台为准。

## 快速开始

```bash
git clone https://github.com/justoneapi-labs/douyin-xingtu-api.git
cd douyin-xingtu-api
export JUSTONEAPI_TOKEN='YOUR_TOKEN'

python3 xingtu.py search '护肤' --page 1
python3 xingtu.py search '护肤' --page 2
python3 xingtu.py detail 'YOUR_XINGTU_AUTHOR_ID'
```

查询详情时，使用已知的星图达人 ID。每条命令发起一次 GET，请求成功时将完整 JSON 输出到标准输出。失败时返回非零退出码。请把真实 Token 留在本地。

## 接口文档

| 命令 | GET 路径 | 查询参数（除 `token`） | 文档 |
|---|---|---|---|
| `search` | `/api/douyin-xingtu/gw/api/gsearch/search_for_author_square/v1` | `keyword`、`page` | [达人搜索 V1](https://docs.justoneapi.com/zh/api/douyin-creator-marketplace-xingtu/creator-search-v1) |
| `detail` | `/api/douyin-xingtu/gw/api/author/get_author_base_info/v1` | `oAuthorId` | [达人详情 V1](https://docs.justoneapi.com/zh/api/douyin-creator-marketplace-xingtu/creator-profile-v1) |

## 离线测试

```bash
python3 -m unittest -v
```

测试使用模拟响应，覆盖请求参数和错误处理，无需 Token。

[巨量星图 API 目录](https://docs.justoneapi.com/zh/api/douyin-creator-marketplace-xingtu/) · [MIT 许可证](LICENSE)
