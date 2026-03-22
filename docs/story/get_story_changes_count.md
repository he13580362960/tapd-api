# 获取需求变更次数

> **来源**: [https://open.tapd.cn/document/api-doc/API文档/api_reference/story/get_story_changes_count.html](https://open.tapd.cn/document/api-doc/API文档/api_reference/story/get_story_changes_count.html)  
> **获取时间**: 2026-03-10 15:19:32

---

# 开放平台文档

- SDK 方法名nodeJspythongolang

- SDK 方法名

- 获取项目下需求变更次数curl 使用 Basic Auth 鉴权调用示例返回结果

- 获取需求ID为 1010158231500625827 的需求变更次数curl 使用 Basic Auth 鉴权调用示例返回结果

- nodeJs

- python

- golang

- curl 使用 Basic Auth 鉴权调用示例

- 返回结果

- curl 使用 Basic Auth 鉴权调用示例

- 返回结果

# #说明

计算符合查询条件的需求变更历史数量并返回

## #SDK 方法名

nodeJs:

[SDK使用方式(opens new window)](https://open.tapd.cn/document/api-doc/SDK/node-README.html)

[插件中使用SDK](/document/plugin-doc/learning/api-and-security/index.html)

方法名::

```
getStoryChangesCount

```

# #url

`https://api.tapd.cn/story_changes/count`

# #支持格式

JSON/XML（默认JSON格式）

# #HTTP请求方式

GET

# #请求数限制

只返回需求变更历史数量

# #请求参数

| 字段名 | 必选 | 类型及范围 | 说明 | 特殊规则 |

| --- | --- | --- | --- | --- |

| id | 否 | integer | 变更历史id |  |

| story_id | 否 | integer | 需求ID |  |

| workspace_id | 是 | integer | 项目ID |  |

| creator | 否 | string | 创建人（操作人） |  |

| created | 否 | datetime | 创建时间（变更时间） | 支持时间查询 |

| change_summary | 否 | string | 需求变更描述 |  |

| comment | 否 | string | 评论 |  |

| changes | 否 | string | 变更详细记录 |  |

| entity_type | 否 | string | 变更的对象类型 |  |

# #调用示例及返回结果

## #获取项目下需求变更次数

### #curl 使用 Basic Auth 鉴权调用示例

`curl -u 'api_user:api_password' 'https://api.tapd.cn/story_changes/count?workspace_id=10158231'`

### #返回结果

```
{
    "status": 1,
    "data": {
        "count": 21
    },
    "info": "success"
}

```

## #获取需求ID为 1010158231500625827 的需求变更次数

### #curl 使用 Basic Auth 鉴权调用示例

`curl -u 'api_user:api_password' 'https://api.tapd.cn/story_changes/count?workspace_id=10158231&story_id=1010158231500625827'`

### #返回结果

```
{
    "status": 1,
    "data": {
        "count": 1
    },
    "info": "success"
}

```

      ←
      [获取需求变更历史](/document/api-doc/API文档/api_reference/story/get_story_changes.html) [获取需求自定义字段配置](/document/api-doc/API文档/api_reference/story/get_story_custom_fields_settings.html)
      →
    
