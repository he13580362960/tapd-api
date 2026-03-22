# 更新版本接口

> **来源**: [https://open.tapd.cn/document/api-doc/API文档/api_reference/setting/update_version.html](https://open.tapd.cn/document/api-doc/API文档/api_reference/setting/update_version.html)  
> **获取时间**: 2026-03-10 15:22:21

---

# 说明 | 开放平台文档

# #说明

更新版本，返回版本更新后的数据

## #SDK 方法名

nodeJs:

[SDK使用方式(opens new window)](https://open.tapd.cn/document/api-doc/SDK/node-README.html)

[插件中使用SDK](/document/plugin-doc/learning/api-and-security/index.html)

方法名::

```
updateVersion

```

# #url

`https://api.tapd.cn/versions`

# #支持格式

JSON/XML（默认JSON格式）

# #HTTP请求方式

POST

# #请求数限制

每次只允许更新一条数据

# #请求参数

| 字段名 | 必选 | 类型及范围 | 说明 |

| --- | --- | --- | --- |

| id | 是 | integer | Version ID |

| workspace_id | 是 | integer | 项目ID |

| modifier | 是 | string | 当前处理人 |

| creator | 否 | string | 提交人 |

| name | 否 | string | 标题 |

| description | 否 | string | 详细描述 |

| owner | 否 | string | 负责人 |

# #调用示例及返回结果

### #curl 使用 Basic Auth 鉴权调用示例

`curl -u "api_user:password" -d "name=uptest3&id=1164851079001000271&workspace_id=64851079&modifier=tapd_api" "https://api.tapd.cn/versions"`

## #返回结果

```
{
    "status": 1,
    "data": {
        "Version": {
            "id": "1164851079001000271",
            "name": "uptest3",
            "description": null,
            "created": "2019-05-15 11:17:52",
            "owner": null,
            "due": null,
            "completed": "0",
            "default": "0",
            "parent_id": null,
            "path": null,
            "module_id": null,
            "start": null,
            "realend": null,
            "testtime": null,
            "realbegin": null,
            "releasetime": null,
            "business_module": null,
            "version_type": null,
            "modifier": "tapd_api",
            "modified_time": null,
            "workspace_id": "64851079",
            "creator": "tapd_api"
        }
    },
    "info": "success"
}

```

# #版本字段说明

## #版本重要字段说明

| 字段 | 说明 |

| --- | --- |

| id | Version ID |

| workspace_id | 项目ID |

| modifier | 当前处理人 |

| name | 标题 |

| description | 详细描述 |

| creator | 提交人 |

| created | 创建时间 |

| modified | 上次修改时间 |

| owner | 负责人 |

      ←
      [获取基线数量接口](/document/api-doc/API文档/api_reference/setting/get_baselines_count.html) [获取项目配置开关](/document/api-doc/API文档/api_reference/setting/get_workspace_setting.html)
      →
    
