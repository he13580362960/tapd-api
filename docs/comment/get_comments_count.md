# 获取评论数量

> **来源**: [https://open.tapd.cn/document/api-doc/API文档/api_reference/comment/get_comments_count.html](https://open.tapd.cn/document/api-doc/API文档/api_reference/comment/get_comments_count.html)  
> **获取时间**: 2026-03-10 15:21:44

---

# 说明 | 开放平台文档

# #说明

计算符合查询条件的评论数量并返回

## #SDK 方法名

nodeJs:

[SDK使用方式(opens new window)](https://open.tapd.cn/document/api-doc/SDK/node-README.html)

[插件中使用SDK](/document/plugin-doc/learning/api-and-security/index.html)

方法名::

```
getCommentsCount

```

# #url

`https://api.tapd.cn/comments/count`

# #支持格式

JSON/XML（默认JSON格式）

# #HTTP请求方式

GET

# #请求数限制

只返回评论数量

# #请求参数

| 字段名 | 必选 | 类型及范围 | 说明 | 特殊规则 |

| --- | --- | --- | --- | --- |

| id | 否 | integer | 评论ID | 支持多ID查询 |

| title | 否 | string | 标题 |  |

| description | 否 | string | 内容 |  |

| author | 否 | string | 评论人 |  |

| entry_type | 否 | string | 评论类型（取值： bug、 bug_remark （流转缺陷时候的评论）、 stories、 tasks 。多个类型间以竖线隔开） | 支持枚举查询 |

| entry_id | 否 | integer | 评论所依附的业务对象实体id |  |

| created | 否 | datetime | 创建时间 | 支持时间查询 |

| modified | 否 | datetime | 最后更改时间 | 支持时间查询 |

| workspace_id | 是 | integer | 项目ID |  |

# #调用示例及返回结果

## #获取项目下评论数量

### #curl 调用示例

`curl -u 'api_user:api_password' 'https://api.tapd.cn/comments/count?workspace_id=10104801'`

### #返回结果

```
{
    "status": 1,
    "data": {
        "count": 61
    },
    "info": "success"
}

```

## #获取某条缺陷评论的数量

### #curl 调用示例

`curl -u 'api_user:api_password' 'https://api.tapd.cn/comments/count?entry_type=bug&amp;entry_id=1010104801074085199&amp;workspace_id=10104801'`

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
      [获取评论](/document/api-doc/API文档/api_reference/comment/get_comments.html) [更新评论接口](/document/api-doc/API文档/api_reference/comment/update_comment.html)
      →
    
