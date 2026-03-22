# 创建模块接口

> **来源**: [https://open.tapd.cn/document/api-doc/API文档/api_reference/setting/add_module.html](https://open.tapd.cn/document/api-doc/API文档/api_reference/setting/add_module.html)  
> **获取时间**: 2026-03-10 15:22:17

---

# 说明 | 开放平台文档

# #说明

新建模块，返回新建模块的数据

## #SDK 方法名

nodeJs:

[SDK使用方式(opens new window)](https://open.tapd.cn/document/api-doc/SDK/node-README.html)

[插件中使用SDK](/document/plugin-doc/learning/api-and-security/index.html)

方法名::

```
addModule

```

# #url

`https://api.tapd.cn/modules`

# #支持格式

JSON/XML（默认JSON格式）

# #HTTP请求方式

POST

# #请求数限制

一次插入一条数据

# #请求参数

| 字段名 | 必选 | 类型及范围 | 说明 |

| --- | --- | --- | --- |

| workspace_id | 是 | integer | 项目ID |

| name | 是 | string | 标题 |

| description | 否 | string | 详细描述 |

| owner | 否 | string | 负责人 |

# #调用示例及返回结果

### #curl 使用 Basic Auth 鉴权调用示例

`curl -u 'api_user:api_password' -d 'workspace_id=10104801&name=创建模块&creator=tapd_api' 'https://api.tapd.cn/modules'`

## #返回结果

```
{
    "status": 1,
    "data": {
        "Module": {
            "id": "1010104801001377443",
            "name": "创建模块",
            "description": "10007",
            "owner": null,
            "created": "2020-11-24 16:53:49"
        }
    },
    "info": "success"
}

```

# #版本字段说明

## #版本字段重要字段说明

| 字段 | 说明 |

| --- | --- |

| id | ID |

| name | 标题 |

| description | 详细描述 |

| created | 创建时间 |

| owner | 负责人 |

      ←
      [更新级联自定义字段侯选值](/document/api-doc/API文档/api_reference/setting/update_cascade_field_options.html) [创建版本接口](/document/api-doc/API文档/api_reference/setting/add_version.html)
      →
    
