# 获取wiki关注人数据

> **来源**: [https://open.tapd.cn/document/api-doc/API文档/api_reference/wiki/get_tapd_wikis_followers.html](https://open.tapd.cn/document/api-doc/API文档/api_reference/wiki/get_tapd_wikis_followers.html)  
> **获取时间**: 2026-03-10 15:21:34

---

# 开放平台文档

- SDK 方法名nodeJspythongolang

- 获取wiki关注人数据curl 使用 Basic Auth 鉴权调用示例返回结果

- nodeJs

- python

- golang

- curl 使用 Basic Auth 鉴权调用示例

- 返回结果

# #说明

返回符合查询条件的所有Wiki关注者（分页显示，默认一页30条）

# #url

`https://api.tapd.cn/tapd_wikis_followers`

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

| workspace_id | 是 | integer | 项目ID |  |

| created | 否 | datetime | 创建时间 | 支持时间查询 |

| wiki_id | 否 | integer | 关联的wiki id |  |

| user | 否 | string | 关注者昵称 |  |

| limit | 否 | integer | 设置返回数量限制，默认为30 |  |

| page | 否 | integer | 返回当前数量限制下第N页的数据，默认为1（第一页） |  |

| order | 否 | string | 排序规则，规则：字段名 ASC或者DESC，然后 urlencode | 如按创建时间逆序：order=created%20desc |

| fields | 否 | string | 设置获取的字段，多个字段间以','逗号隔开 |  |

# #调用示例及返回结果

## #获取wiki关注人数据

### #curl 使用 Basic Auth 鉴权调用示例

`curl -u 'api_user:api_password' 'https://api.tapd.cn/tapd_wikis_followers?workspace_id=10104801'`

### #返回结果

```
{
  "status": 1,
  "data": [
    {
      "UserFollows": {
        "id": "1220358001000000595",
        "workspace_id": "20358001",
        "created": "2020-10-26 14:47:15",
        "user": "aidenxiao",
        "wiki_id": "1220358001000044887"
      }
    }
  ],
  "info": "success"
}

```

      ←
      [获取wiki drawio数据](/document/api-doc/API文档/api_reference/wiki/get_tapd_wikis_drawios.html) [获取wiki关注人数量](/document/api-doc/API文档/api_reference/wiki/get_tapd_wikis_followers_count.html)
      →
    
