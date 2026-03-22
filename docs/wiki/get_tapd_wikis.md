# 获取 wiki

> **来源**: [https://open.tapd.cn/document/api-doc/API文档/api_reference/wiki/get_tapd_wikis.html](https://open.tapd.cn/document/api-doc/API文档/api_reference/wiki/get_tapd_wikis.html)  
> **获取时间**: 2026-03-10 15:21:31

---

# 说明 | 开放平台文档

# #说明

返回符合查询条件的所有Wiki（分页显示，默认一页30条）

## #SDK 方法名

nodeJs:

[SDK使用方式(opens new window)](https://open.tapd.cn/document/api-doc/SDK/node-README.html)

[插件中使用SDK](/document/plugin-doc/learning/api-and-security/index.html)

方法名::

```
getTapdWikis

```

# #url

`https://api.tapd.cn/tapd_wikis`

# #支持格式

JSON/XML（默认JSON格式）

# #HTTP请求方式

GET

# #请求数限制

默认返回 30 条。可通过传 limit 参数设置，最大取 200。也可以传 page 参数翻页

# #请求参数

| 字段名 | 必选 | 类型及范围 | 说明 | 特殊规则 |

| --- | --- | --- | --- | --- |

| id | 否 | integer | id |  |

| name | 否 | string | 标题 |  |

| modifier | 否 | string | 修改人 |  |

| creator | 否 | string | 创建人 |  |

| note | 否 | string | 备注 |  |

| view_count | 否 | string | 浏览量 |  |

| created | 否 | datetime | 创建时间 | 支持时间查询 |

| modified | 否 | datetime | 最后修改时间 | 支持时间查询 |

| workspace_id | 是 | integer | 项目ID |  |

| limit | 否 | integer | 设置返回数量限制，默认为30 |  |

| page | 否 | integer | 返回当前数量限制下第N页的数据，默认为1（第一页） |  |

| order | 否 | string | 排序规则，规则：字段名 ASC或者DESC，然后 urlencode | 如按创建时间逆序：order=created%20desc |

| fields | 否 | string | 设置获取的字段，多个字段间以','逗号隔开 |  |

# #调用示例及返回结果

## #获取项目下的wiki

### #curl 使用 Basic Auth 鉴权调用示例

`curl -u 'api_user:api_password' 'https://api.tapd.cn/tapd_wikis?workspace_id=10104801'`

### #返回结果

```
{
    "status": 1,
    "data": [
        {
            "Wiki": {
                "id": "1210104801000043827",
                "name": "test888",
                "workspace_id": "10104801",
                "description": "",
                "markdown_description": "",
                "is_rich": "0",
                "parent_wiki_id": "0",
                "note": "",
                "view_count": "0",
                "created": "2020-08-25 11:24:44",
                "creator": "dev",
                "modified": "2020-08-25 11:24:44",
                "modifier": "dev"
            }
        },
        {
            "Wiki": {
                "id": "1210104801000043825",
                "name": "test888",
                "workspace_id": "10104801",
                "description": "",
                "markdown_description": "",
                "is_rich": "0",
                "parent_wiki_id": "0",
                "note": "",
                "view_count": "1",
                "created": "2020-08-25 11:22:24",
                "creator": "dev",
                "modified": "2020-08-25 11:22:24",
                "modifier": "dev"
            }
        },
        {
            "Wiki": {
                "id": "1210104801000043823",
                "name": "test888",
                "workspace_id": "10104801",
                "description": "",
                "markdown_description": "wfwwf4",
                "is_rich": "0",
                "parent_wiki_id": "0",
                "note": "",
                "view_count": "4",
                "created": "2020-08-25 11:22:20",
                "creator": "dev",
                "modified": "2020-08-25 15:39:05",
                "modifier": "dev"
            }
        }
    ],
    "info": "success"
}

```

# #Wiki字段说明

## #Wiki重要字段说明

| 字段 | 说明 |

| --- | --- |

| id | ID |

| name | 标题 |

| description | 富文本 |

| markdown_description | Markdown |

| parent_wiki_id | 父wiki ID |

| author | 修改人 |

| creator | 创建人 |

| note | 备注 |

| view_count | 浏览量 |

| created | 创建时间 |

| modified | 最后修改时间 |

| modifier | 最后修改人 |

| workspace_id | 项目ID |

      ←
      [创建 wiki](/document/api-doc/API文档/api_reference/wiki/add_tapd_wiki.html) [获取 Wiki 数量](/document/api-doc/API文档/api_reference/wiki/get_tapd_wikis_count.html)
      →
    
