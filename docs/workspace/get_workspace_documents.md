# 获取项目文档

> **来源**: [https://open.tapd.cn/document/api-doc/API文档/api_reference/workspace/get_workspace_documents.html](https://open.tapd.cn/document/api-doc/API文档/api_reference/workspace/get_workspace_documents.html)  
> **获取时间**: 2026-03-10 15:22:01

---

# 开放平台文档

- SDK 方法名nodeJspythongolang

- 项目文档重要字段说明

- nodeJs

- python

- golang

# #说明

获取项目文档

# #url

`https://api.tapd.cn/documents/get_workspace_documents`

# #支持格式

JSON/XML（默认JSON格式）

# #HTTP请求方式

GET

# #请求数限制

默认返回 30 条，可通过传 limit 参数设置，最大取 200

# #请求参数

| 字段名 | 必选 | 类型及范围 | 说明 | 特殊规则 |

| --- | --- | --- | --- | --- |

| workspace_id | 是 | integer | 项目ID |  |

| limit | 否 | integer | 设置返回数量限制，默认为30 |  |

| page | 否 | integer | 返回当前数量限制下第N页的数据，默认为1（第一页） |  |

| fields | 否 | string | 设置获取的字段，多个字段间以','逗号隔开 |  |

# #调用示例

`curl -u 'api_user:api_password' 'https://api.tapd.cn/documents/get_workspace_documents?workspace_id=20003271'`

# #返回结果

```
 {
  "status": 1,
  "data": [
    {
      "Document": {
        "id": "1147043561001001330",
        "workspace_id": "47043561",
        "name": "熟悉思维导图",
        "type": "mindmap",
        "folder_id": "1147043561001000694",
        "creator": "TAPD",
        "modifier": "TAPD",
        "status": null,
        "created": "2021-09-09 16:08:52",
        "modified": "2021-09-09 16:08:52"
      }
    },
    {
      "Document": {
        "id": "1147043561001001329",
        "workspace_id": "47043561",
        "name": "文档功能使用秘籍",
        "type": "word",
        "folder_id": "1147043561001000694",
        "creator": "TAPD",
        "modifier": "TAPD",
        "status": null,
        "created": "2021-09-09 16:08:51",
        "modified": "2021-09-09 16:08:51"
      }
    }
  ],
  "info": "success"
}

```

# #项目文档字段说明

## #项目文档重要字段说明

| 字段 | 说明 |

| --- | --- |

| id | ID |

| workspace_id | 项目ID |

| name | 标题 |

| type | 文档类型 |

| folder_id | 文件夹ID |

| creator | 创建人 |

| modifier | 最后修改人 |

| created | 创建时间 |

| modified | 最后修改时间 |

      ←
      [更新项目信息](/document/api-doc/API文档/api_reference/workspace/update_workspace_info.html) [设置自定义工作日历](/document/api-doc/API文档/api_reference/workspace/set_custom_work_calendar.html)
      →
    
