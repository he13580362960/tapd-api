# 获取wiki可访问范围人员及用户组

> **来源**: [https://open.tapd.cn/document/api-doc/API文档/api_reference/wiki/get_tapd_wikis_entity_permissions.html](https://open.tapd.cn/document/api-doc/API文档/api_reference/wiki/get_tapd_wikis_entity_permissions.html)  
> **获取时间**: 2026-03-10 15:21:36

---

# 开放平台文档

- SDK 方法名nodeJspythongolang

- 返回结果

- nodeJs

- python

- golang

# #说明

返回符合查询条件的wiki可访问范围人员及用户组
注：仅当这个 wiki 的 is_private 为 1 才需要调用此接口

# #url

`https://api.tapd.cn/tapd_wikis_entity_permissions`

# #支持格式

JSON/XML（默认JSON格式）

# #HTTP请求方式

GET

# #请求数限制

默认返回 30 条。可通过传 limit 参数设置，最大取 200。也可以传 page 参数翻页

# #请求参数

| 字段名 | 必选 | 类型及范围 | 说明 | 特殊规则 |

| --- | --- | --- | --- | --- |

| workspace_id | 是 | integer | 项目ID |  |

| wiki_id | 是 | integer | wiki ID |  |

| target_type | 否 | string | 可访问的类型（role_id表示用户组，user_id表示用户） |  |

| target_id | 否 | integer | 用户ID或用户组ID |  |

| limit | 否 | integer | 设置返回数量限制，默认为30 |  |

| page | 否 | integer | 返回当前数量限制下第N页的数据，默认为1（第一页） |  |

| order | 否 | string | 排序规则，规则：字段名 ASC或者DESC，然后 urlencode | 如按创建时间逆序：order=created%20desc |

| fields | 否 | string | 设置获取的字段，多个字段间以','逗号隔开 |  |

# #调用示例及返回结果

`curl -u 'api_user:api_password' 'https://api.tapd.cn/tapd_wikis_entity_permissions?workspace_id=10104801&wiki_id=1210104801001897607'`

## #返回结果

```
{
  "status": 1,
  "data": [
    {
      "EntityPermission": {
        "id": "1210158241000001519",
        "workspace_id": "10158241",
        "entry_type": "wiki",
        "target_type": "role_id",
        "target_id": "1000000000000000002",
        "wiki_id": "1210158241000048769"
      }
    },
    {
      "EntityPermission": {
        "id": "1210158241000001517",
        "workspace_id": "10158241",
        "entry_type": "wiki",
        "target_type": "role_id",
        "target_id": "1000000000000000009",
        "wiki_id": "1210158241000048769"
      }
    },
    {
      "EntityPermission": {
        "id": "1210158241000001515",
        "workspace_id": "10158241",
        "entry_type": "wiki",
        "target_type": "role_id",
        "target_id": "1000000000000000002",
        "wiki_id": "1210158241000048769"
      }
    },
    {
      "EntityPermission": {
        "id": "1210158241000001513",
        "workspace_id": "10158241",
        "entry_type": "wiki",
        "target_type": "nick",
        "target_id": "jmyan",
        "wiki_id": "1210158241000048769"
      }
    },
    {
      "EntityPermission": {
        "id": "1210158241000001511",
        "workspace_id": "10158241",
        "entry_type": "wiki",
        "target_type": "nick",
        "target_id": "austwayliu",
        "wiki_id": "1210158241000048769"
      }
    },
    {
      "EntityPermission": {
        "id": "1210158241000001509",
        "workspace_id": "10158241",
        "entry_type": "wiki",
        "target_type": "nick",
        "target_id": "austwayliu",
        "wiki_id": "1210158241000048769"
      }
    }
  ],
  "info": "success"
}

```

# #返回字段说明

##返回字段说明

| 字段 | 说明 |

| --- | --- |

| id | 记录ID |

| workspace_id | 项目ID |

| entry_type | 固定值 wiki |

| target_type | 可访问的类型（role_id表示用户组，nick表示用户昵称） |

| target_id | 用户昵称或用户组ID |

| wiki_id | wiki ID |

      ←
      [获取wiki关注人数量](/document/api-doc/API文档/api_reference/wiki/get_tapd_wikis_followers_count.html) [获取wiki标签信息](/document/api-doc/API文档/api_reference/wiki/get_tapd_wikis_tags.html)
      →
    
