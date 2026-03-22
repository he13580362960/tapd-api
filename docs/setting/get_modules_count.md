# 获取模块数量接口

> **来源**: [https://open.tapd.cn/document/api-doc/API文档/api_reference/setting/get_modules_count.html](https://open.tapd.cn/document/api-doc/API文档/api_reference/setting/get_modules_count.html)  
> **获取时间**: 2026-03-10 15:22:20

---

# 说明 | 开放平台文档

# #说明

计算符合查询条件的模块数量并返回

## #SDK 方法名

nodeJs:

[SDK使用方式(opens new window)](https://open.tapd.cn/document/api-doc/SDK/node-README.html)

[插件中使用SDK](/document/plugin-doc/learning/api-and-security/index.html)

方法名::

```
getModulesCount

```

# #url

`https://api.tapd.cn/modules/count`

# #支持格式

JSON/XML（默认JSON格式）

# #HTTP请求方式

GET

# #请求数限制

只返回模块数量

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

## #获取项目下模块的数量

### #curl 使用 Basic Auth 鉴权调用示例

`curl -u 'api_user:api_password' 'https://api.tapd.cn/modules/count?workspace_id=10158231'`

`curl 'Authorization: Bearer ACCESS_TOKEN' 'https://api.tapd.cn/modules/count?workspace_id=10158231'`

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
      [获取模块接口](/document/api-doc/API文档/api_reference/setting/get_modules.html) [获取版本接口](/document/api-doc/API文档/api_reference/setting/get_versions.html)
      →
    
