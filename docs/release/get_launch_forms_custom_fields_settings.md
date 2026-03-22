# 获取发布评审自定义字段

> **来源**: [https://open.tapd.cn/document/api-doc/API文档/api_reference/release/get_launch_forms_custom_fields_settings.html](https://open.tapd.cn/document/api-doc/API文档/api_reference/release/get_launch_forms_custom_fields_settings.html)  
> **获取时间**: 2026-03-10 15:21:26

---

# 开放平台文档

- SDK 方法名nodeJspythongolang

- 获取发布评审自定义字段配置curl 调用示例返回结果

- nodeJs

- python

- golang

- curl 调用示例

- 返回结果

# #说明

获取发布评审自定义字段配置

# #url

`https://api.tapd.cn/launch_forms/custom_fields_settings`

# #支持格式

JSON/XML（默认JSON格式）

# #HTTP请求方式

GET

# #请求数限制

一次只能获取一个项目的配置

# #请求参数

| 字段名 | 必选 | 类型及范围 | 说明 | 特殊规则 |

| --- | --- | --- | --- | --- |

| workspace_id | 是 | integer | 项目ID |  |

# #调用示例及返回结果

## #获取发布评审自定义字段配置

### #curl 调用示例

`curl -u 'api_user:api_password' 'https://api.tapd.cn/launch_forms/custom_fields_settings?workspace_id=20003271'`

### #返回结果

```
{
    "status": 1,
    "data": [
        {
            "CustomFieldConfig": {
                "id": "1120003271001000004",
                "workspace_id": "20003271",
                "entry_type": "launchform",
                "custom_field": "custom_field_one",
                "type": "textarea",
                "name": "DB变更",
                "options": null,
                "enabled": "1",
                "sort": null,
                "memo": null
            }
        }
    ],
    "info": "success"
}

```

# #返回字段说明

| 字段名 | 说明 |

| --- | --- |

| id | 自定义字段配置的ID |

| workspace_id | 所属项目ID |

| entry_type | 所属实体对象 |

| custom_field | 自定义字段标识（英文名） |

| type | 输入类型 |

| name | 自定义字段显示名称 |

| options | 自定义字段可选值 |

| enabled | 是否启用 |

| sort | 显示时排序系数 |

      ←
      [获取发布评审数量接口](/document/api-doc/API文档/api_reference/release/get_launch_forms_count.html) [获取发布评审模板](/document/api-doc/API文档/api_reference/release/get_launch_forms_templates.html)
      →
    
