# 获取迭代自定义字段配置

> **来源**: [https://open.tapd.cn/document/api-doc/API文档/api_reference/iteration/get_iteration_custom_fields_settings.html](https://open.tapd.cn/document/api-doc/API文档/api_reference/iteration/get_iteration_custom_fields_settings.html)  
> **获取时间**: 2026-03-10 15:20:41

---

# 说明 | 开放平台文档

# #说明

获取迭代自定义字段配置

## #SDK 方法名

nodeJs:

[SDK使用方式(opens new window)](https://open.tapd.cn/document/api-doc/SDK/node-README.html)

[插件中使用SDK](/document/plugin-doc/learning/api-and-security/index.html)

方法名::

```
getIterationCustomFieldsSettings

```

# #url

`https://api.tapd.cn/iterations/custom_fields_settings`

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

## #获取迭代自定义字段配置

### #curl 使用 Basic Auth 鉴权调用示例

`curl -u 'api_user:api_password' 'https://api.tapd.cn/iterations/custom_fields_settings?workspace_id=10158231'`

### #返回结果

```
{
    "status": 1,
    "data": [
        {
            "CustomFieldConfig": {
                "id": "1010158231214902319",
                "workspace_id": "10158231",
                "entry_type": "iteration",
                "custom_field": "custom_field_50",
                "type": "text",
                "name": "倒计时",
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

| 字段 | 说明 |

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
      [创建迭代](/document/api-doc/API文档/api_reference/iteration/add_iteration.html) [获取迭代](/document/api-doc/API文档/api_reference/iteration/get_iterations.html)
      →
    
