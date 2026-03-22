# 获取发布评审模板

> **来源**: [https://open.tapd.cn/document/api-doc/API文档/api_reference/release/get_launch_forms_templates.html](https://open.tapd.cn/document/api-doc/API文档/api_reference/release/get_launch_forms_templates.html)  
> **获取时间**: 2026-03-10 15:21:27

---

# 开放平台文档

- SDK 方法名nodeJspythongolang

- 获取发布评审模板curl 使用 Basic Auth 鉴权调用示例返回结果

- nodeJs

- python

- golang

- curl 使用 Basic Auth 鉴权调用示例

- 返回结果

# #说明

获取发布评审模板

# #url

`https://api.tapd.cn/launch_forms/templates`

# #支持格式

JSON/XML（默认JSON格式）

# #HTTP请求方式

GET

# #请求数限制

默认获取所有数据

# #请求参数

| 字段名 | 必选 | 类型及范围 | 说明 | 特殊规则 |

| --- | --- | --- | --- | --- |

| workspace_id | 是 | integer | 项目ID |  |

# #调用示例及返回结果

## #获取发布评审模板

### #curl 使用 Basic Auth 鉴权调用示例

`curl -u 'api_user:api_password' 'https://api.tapd.cn/launch_forms/templates?workspace_id=20042301'`

### #返回结果

```
{
    "status": 1,
    "data": [
        {
            "template": {
                "id": "1120042301001000009",
                "name": "系统默认流程"
            }
        },
        {
            "template": {
                "id": "1120042301001000076",
                "name": "广告歌"
            }
        },
        {
            "template": {
                "id": "1120042301001000077",
                "name": "广告歌"
            }
        },
        {
            "template": {
                "id": "1120042301001000078",
                "name": "广告歌"
            }
        },
        {
            "template": {
                "id": "1120042301001000079",
                "name": "迭代"
            }
        }
    ],
    "info": "success"
}

```

# #返回字段说明

| 字段 | 说明 |

| --- | --- |

| name | 模板名称 |

| id | 模板ID |

      ←
      [获取发布评审自定义字段](/document/api-doc/API文档/api_reference/release/get_launch_forms_custom_fields_settings.html) [获取发布评审日志](/document/api-doc/API文档/api_reference/release/get_lauch_forms_activity_logs.html)
      →
    
