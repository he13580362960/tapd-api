# 获取任务变更次数

> **来源**: [https://open.tapd.cn/document/api-doc/API文档/api_reference/task/get_task_changes_count.html](https://open.tapd.cn/document/api-doc/API文档/api_reference/task/get_task_changes_count.html)  
> **获取时间**: 2026-03-10 15:20:49

---

# 说明 | 开放平台文档

# #说明

计算符合查询条件的任务变更历史数量并返回

## #SDK 方法名

nodeJs:

[SDK使用方式(opens new window)](https://open.tapd.cn/document/api-doc/SDK/node-README.html)

[插件中使用SDK](/document/plugin-doc/learning/api-and-security/index.html)

方法名::

```
getTaskChangesCount

```

# #url

`https://api.tapd.cn/task_changes/count`

# #支持格式

JSON/XML（默认JSON格式）

# #HTTP请求方式

GET

# #请求数限制

只返回任务变更历史数量

# #请求参数

| 字段名 | 必选 | 类型及范围 | 说明 | 特殊规则 |

| --- | --- | --- | --- | --- |

| id | 否 | integer | id | 支持多ID查询 |

| workspace_id | 是 | integer | 项目ID |  |

| task_id | 否 | integer | 任务ID |  |

| creator | 否 | string | 创建人（操作人） |  |

| created | 否 | datetime | 创建时间（变更时间） | 支持时间查询 |

| change_summary | 否 | string | 需求变更描述 |  |

| comment | 否 | string | 评论 |  |

| changes | 否 | string | 变更详细记录 |  |

| entity_type | 否 | string | 变更的对象类型 |  |

# #调用示例及返回结果

## #获取项目下任务变更次数

### #curl 使用 Basic Auth 鉴权调用示例

`curl -u 'api_user:api_password' 'https://api.tapd.cn/task_changes/count?workspace_id=10158231'`

### #返回结果

```
{
    "status": 1,
    "data": {
        "count": 42
    },
    "info": "success"
}

```

获取任务ID为 1010158231500600411 的任务变更次数

### #curl 使用 Basic Auth 鉴权调用示例

`curl -u 'api_user:api_password' 'https://api.tapd.cn/task_changes/count?workspace_id=10158231&task_id=1010158231500600411'`

### #返回结果

```
{
    "status": 1,
    "data": {
        "count": 2
    },
    "info": "success"
}

```

      ←
      [获取任务变更历史](/document/api-doc/API文档/api_reference/task/get_task_changes.html) [获取任务自定义字段配置](/document/api-doc/API文档/api_reference/task/get_task_custom_fields_settings.html)
      →
    
