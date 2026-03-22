# 获取发布计划接口

> **来源**: [https://open.tapd.cn/document/api-doc/API文档/api_reference/release/get_new_releases.html](https://open.tapd.cn/document/api-doc/API文档/api_reference/release/get_new_releases.html)  
> **获取时间**: 2026-03-10 15:21:20

---

# 说明 | 开放平台文档

# #说明

返回符合查询条件的所有发布计划（分页显示，默认一页30条）
[旧版发布计划列表接口](https://open.tapd.cn/document/api-doc/API文档/api_reference/release/get_releases.html)

## #SDK 方法名

nodeJs:

[SDK使用方式(opens new window)](https://open.tapd.cn/document/api-doc/SDK/node-README.html)

[插件中使用SDK](/document/plugin-doc/learning/api-and-security/index.html)

方法名::

```
getNewReleases

```

# #url

`https://api.tapd.cn/new_releases`

# #支持格式

JSON/XML（默认JSON格式）

# #HTTP请求方式

GET

# #请求数限制

默认返回 30 条。可通过传 limit 参数设置，最大取 200。也可以传 page 参数翻页

# #请求参数

| 字段名 | 必选 | 类型及范围 | 说明 | 特殊规则 |

| --- | --- | --- | --- | --- |

| id | 否 | integer | id | 支持多ID查询 |

| workspace_id | 是 | integer | 项目ID |  |

| name | 否 | string | 标题 | 支持模糊匹配 |

| description | 否 | string | 详细描述 |  |

| startdate | 否 | date | 开始时间 |  |

| enddate | 否 | date | 结束时间 |  |

| creator | 否 | string | 创建人 |  |

| created | 否 | datetime | 创建时间 | 支持时间查询 |

| modified | 否 | timestamp | 最后修改时间 | 支持时间查询 |

| status | 否 | enum('done','open') | 状态 |  |

| limit | 否 | integer | 设置返回数量限制，默认为30 |  |

| page | 否 | integer | 返回当前数量限制下第N页的数据，默认为1（第一页） |  |

| order | 否 | string | 排序规则，规则：字段名 ASC或者DESC，然后 urlencode | 如按创建时间逆序：order=created%20desc |

| fields | 否 | string | 设置获取的字段，多个字段间以','逗号隔开 |  |

# #调用示例及返回结果

## #获取项目下发布计划

### #curl 调用示例

`curl -u 'api_user:api_password' 'https://api.tapd.cn/new_releases?workspace_id=10158231'`

### #返回结果

```
{
    "status": 1,
    "data": [
        {
            "Release": {
                "id": "1010158231100000905",
                "workspace_id": "10158231",
                "name": "发布计划1",
                "description": "熟悉敏捷研发全生命周期",
                "startdate": "2017-06-12",
                "enddate": "2017-07-07",
                "creator": "anyechen",
                "created": "2017-06-20 16:49:01",
                "modified": "2017-06-20 16:49:01",
                "status": "open"
            }
        }
    ],
    "info": "success"
}

```

# #发布计划字段说明

## #发布计划重要字段说明

| 字段 | 说明 |

| --- | --- |

| id | id |

| workspace_id | 项目ID |

| name | 标题 |

| description | 详细描述 |

| startdate | 开始时间 |

| enddate | 结束时间 |

| creator | 结束时间 |

| created | 创建时间 |

| modified | 最后修改时间 |

| status | 状态 |

      ←
      [获取发布评审依据](/document/api-doc/API文档/api_reference/release/get_launch_accessories.html) [获取发布计划数量接口](/document/api-doc/API文档/api_reference/release/get_new_releases_count.html)
      →
    
