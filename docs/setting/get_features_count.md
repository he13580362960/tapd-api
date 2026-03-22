# 获取特性数量接口

> **来源**: [https://open.tapd.cn/document/api-doc/API文档/api_reference/setting/get_features_count.html](https://open.tapd.cn/document/api-doc/API文档/api_reference/setting/get_features_count.html)  
> **获取时间**: 2026-03-10 15:22:30

---

# 开放平台文档

- SDK 方法名nodeJspythongolangcurl 使用 Basic Auth 鉴权调用示例返回结果

- nodeJs

- python

- golang

- curl 使用 Basic Auth 鉴权调用示例

- 返回结果

# #说明

计算符合查询条件的特性数量并返回

# #url

`https://api.tapd.cn/features/count`

# #支持格式

JSON/XML（默认JSON格式）

# #HTTP请求方式

GET

# #请求数限制

只返回特性数量

# #请求参数

| 字段名 | 必选 | 类型及范围 | 说明 | 特殊规则 |

| --- | --- | --- | --- | --- |

| id | 否 | integer | id | 支持多ID查询 |

| name | 否 | string | 标题 | 支持模糊匹配 |

| description | 否 | string | 详细描述 |  |

| owner | 否 | string | 负责人 |  |

| created | 否 | datetime | 创建时间 | 支持时间查询 |

| workspace_id | 是 | integer | 项目ID |  |

# #调用示例及返回结果

### #curl 使用 Basic Auth 鉴权调用示例

`curl -u 'api_user:api_password' 'https://api.tapd.cn/features/count?workspace_id=10104801'`

`curl 'Authorization: Bearer ACCESS_TOKEN' 'https://api.tapd.cn/features/count?workspace_id=10104801'`

### #返回结果

```
{
    "status": 1,
    "data": {
        "count": 6
    },
    "info": "success"
}

```

      ←
      [获取特性接口](/document/api-doc/API文档/api_reference/setting/get_features.html) [获取基线接口](/document/api-doc/API文档/api_reference/setting/get_baselines.html)
      →
    
