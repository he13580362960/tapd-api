# 获取特性接口

> **来源**: [https://open.tapd.cn/document/api-doc/API文档/api_reference/setting/get_features.html](https://open.tapd.cn/document/api-doc/API文档/api_reference/setting/get_features.html)  
> **获取时间**: 2026-03-10 15:22:29

---

# 开放平台文档

- SDK 方法名nodeJspythongolang

- 获取项目下的特性信息curl 使用 Basic Auth 鉴权调用示例返回结果

- 特性重要字段说明

- nodeJs

- python

- golang

- curl 使用 Basic Auth 鉴权调用示例

- 返回结果

# #说明

返回符合查询条件的所有特性（分页显示，默认一页30条）

# #url

`https://api.tapd.cn/features`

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

| name | 否 | string | 标题 | 支持模糊匹配 |

| description | 否 | string | 详细描述 |  |

| owner | 否 | string | 负责人 |  |

| created | 否 | datetime | 创建时间 | 支持时间查询 |

| workspace_id | 是 | integer | 项目ID |  |

| limit | 否 | integer | 设置返回数量限制，默认为30 |  |

| page | 否 | integer | 返回当前数量限制下第N页的数据，默认为1（第一页） |  |

| order | 否 | string | 排序规则，规则：字段名 ASC或者DESC，然后 urlencode | 如按创建时间逆序：order=created%20desc |

| fields | 否 | string | 设置获取的字段，多个字段间以','逗号隔开 |  |

# #调用示例及返回结果

## #获取项目下的特性信息

### #curl 使用 Basic Auth 鉴权调用示例

`curl -u 'api_user:api_password' 'https://api.tapd.cn/features?workspace_id=10104801'`

`curl 'Authorization: Bearer ACCESS_TOKEN' 'https://api.tapd.cn/features?workspace_id=10104801'`

### #返回结果

```
{
    "status": 1,
    "data": [
        {
            "Feature": {
                "id": "1010104801000049305",
                "name": "创建1",
                "description": "jx",
                "created": "2020-11-24 16:58:15",
                "owner": "",
                "due": "1970-01-01",
                "completed": "0",
                "default": "0",
                "module_id": "1010104801007551425",
                "release_id": "0",
                "release_name": "",
                "priority": "0",
                "estimate": "0",
                "estimate_completed": "0",
                "modified": "2020-11-30 17:26:39",
                "workspace_id": "10104801"
            }
        }
    ],
    "info": "success"
}

```

# #特性字段说明

## #特性重要字段说明

| 字段 | 说明 |

| --- | --- |

| id | ID |

| name | 标题 |

| description | 详细描述 |

| completed | 完成状态 |

| due | 预计结束时间 |

| created | 创建时间 |

| module_id | 模块id |

| modified | 最后修改时间 |

| workspace_id | 项目id |

      ←
      [更新特性接口](/document/api-doc/API文档/api_reference/setting/update_feature.html) [获取特性数量接口](/document/api-doc/API文档/api_reference/setting/get_features_count.html)
      →
    
