# 获取迭代

> **来源**: [https://open.tapd.cn/document/api-doc/API文档/api_reference/iteration/get_iterations.html](https://open.tapd.cn/document/api-doc/API文档/api_reference/iteration/get_iterations.html)  
> **获取时间**: 2026-03-10 15:20:42

---

# 说明 | 开放平台文档

# #说明

返回符合查询条件的所有迭代（分页显示，默认一页30条）

## #SDK 方法名

nodeJs:

[SDK使用方式(opens new window)](https://open.tapd.cn/document/api-doc/SDK/node-README.html)

[插件中使用SDK](/document/plugin-doc/learning/api-and-security/index.html)

方法名::

```
getIterations

```

# #url

`https://api.tapd.cn/iterations`

# #支持格式

JSON/XML（默认JSON格式）

# #HTTP请求方式

GET

# #请求数限制

默认返回 30 条。可通过传 limit 参数设置，最大取 200。也可以传 page 参数翻页

# #请求参数

| 字段名 | 必选 | 类型及范围 | 说明 | 特殊规则 |

| --- | --- | --- | --- | --- |

| id | 否 | integer | ID | 支持多ID查询 |

| name | 否 | string | 标题 | 支持模糊匹配 |

| workspace_id | 是 | integer | 项目ID |  |

| description | 否 | string | 详细描述 |  |

| startdate | 否 | date | 开始时间 | 支持时间查询 |

| enddate | 否 | date | 结束时间 | 支持时间查询 |

| workitem_type_id | 否 | integer | 迭代类别 |  |

| plan_app_id | 否 | integer | 计划应用ID |  |

| status | 否 | string | 状态（系统状态open/done，自定义状态可传中文） |  |

| creator | 否 | string | 创建人 |  |

| created | 否 | datetime | 创建时间 | 支持时间查询 |

| modified | 否 | datetime | 最后修改时间 | 支持时间查询 |

| completed | 否 | datetime | 完成时间 |  |

| locker | 否 | string | 锁定人 |  |

| custom_field_* | 否 | string或者integer | 自定义字段参数 |  |

| limit | 否 | integer | 设置返回数量限制，默认为30 |  |

| page | 否 | integer | 返回当前数量限制下第N页的数据，默认为1（第一页） |  |

| order | 否 | string | 排序规则，规则：字段名 ASC或者DESC，然后 urlencode | 如按创建时间逆序：order=created%20desc |

| fields | 否 | string | 设置获取的字段，多个字段间以','逗号隔开 |  |

# #调用示例及返回结果

## #获取项目下迭代

### #curl 使用 Basic Auth 鉴权调用示例

`curl -u 'api_user:api_password' 'https://api.tapd.cn/iterations?workspace_id=10158231'`

### #返回结果

```
{
    "status": 1,
    "data": [
        {
            "Iteration": {
                "id": "1010158231000388075",
                "name": "迭代2",
                "workspace_id": "10158231",
                "startdate": "2017-06-26",
                "enddate": "2017-07-07",
                "status": "open",
                "release_id": null,
                "description": "熟悉敏捷迭代开发",
                "creator": "anyechen",
                "created": "2017-06-20 16:49:05",
                "modified": "2017-06-20 16:49:05",
                "completed": null,
                "custom_field_1": null,
                "custom_field_2": null,
                "custom_field_3": null,
                "custom_field_4": null,
                "custom_field_5": null,
                "custom_field_6": null,
                "custom_field_7": null,
                "custom_field_8": null,
                "custom_field_9": null,
                "custom_field_10": null,
                "custom_field_11": null,
                "custom_field_12": null,
                "custom_field_13": null,
                "custom_field_14": null,
                "custom_field_15": null,
                "custom_field_16": null,
                "custom_field_17": null,
                "custom_field_18": null,
                "custom_field_19": null,
                "custom_field_20": null,
                "custom_field_21": null,
                "custom_field_22": null,
                "custom_field_23": null,
                "custom_field_24": null,
                "custom_field_25": null,
                "custom_field_26": null,
                "custom_field_27": null,
                "custom_field_28": null,
                "custom_field_29": null,
                "custom_field_30": null,
                "custom_field_31": null,
                "custom_field_32": null,
                "custom_field_33": null,
                "custom_field_34": null,
                "custom_field_35": null,
                "custom_field_36": null,
                "custom_field_37": null,
                "custom_field_38": null,
                "custom_field_39": null,
                "custom_field_40": null,
                "custom_field_41": null,
                "custom_field_42": null,
                "custom_field_43": null,
                "custom_field_44": null,
                "custom_field_45": null,
                "custom_field_46": null,
                "custom_field_47": null,
                "custom_field_48": null,
                "custom_field_49": null,
                "custom_field_50": null
            }
        },
        {
            "Iteration": {
                "id": "1010158231000388073",
                "name": "迭代1",
                "workspace_id": "10158231",
                "startdate": "2017-06-12",
                "enddate": "2017-06-23",
                "status": "open",
                "release_id": null,
                "description": "熟悉敏捷迭代开发",
                "creator": "anyechen",
                "created": "2017-06-20 16:49:03",
                "modified": "2017-06-20 16:49:03",
                "completed": null,
                "custom_field_1": null,
                "custom_field_2": null,
                "custom_field_3": null,
                "custom_field_4": null,
                "custom_field_5": null,
                "custom_field_6": null,
                "custom_field_7": null,
                "custom_field_8": null,
                "custom_field_9": null,
                "custom_field_10": null,
                "custom_field_11": null,
                "custom_field_12": null,
                "custom_field_13": null,
                "custom_field_14": null,
                "custom_field_15": null,
                "custom_field_16": null,
                "custom_field_17": null,
                "custom_field_18": null,
                "custom_field_19": null,
                "custom_field_20": null,
                "custom_field_21": null,
                "custom_field_22": null,
                "custom_field_23": null,
                "custom_field_24": null,
                "custom_field_25": null,
                "custom_field_26": null,
                "custom_field_27": null,
                "custom_field_28": null,
                "custom_field_29": null,
                "custom_field_30": null,
                "custom_field_31": null,
                "custom_field_32": null,
                "custom_field_33": null,
                "custom_field_34": null,
                "custom_field_35": null,
                "custom_field_36": null,
                "custom_field_37": null,
                "custom_field_38": null,
                "custom_field_39": null,
                "custom_field_40": null,
                "custom_field_41": null,
                "custom_field_42": null,
                "custom_field_43": null,
                "custom_field_44": null,
                "custom_field_45": null,
                "custom_field_46": null,
                "custom_field_47": null,
                "custom_field_48": null,
                "custom_field_49": null,
                "custom_field_50": null
            }
        }
    ],
    "info": "success"
}

```

# #迭代字段说明

## #迭代重要字段说明

| 字段 | 说明 |

| --- | --- |

| id | ID |

| name | 标题 |

| workspace_id | 项目ID |

| description | 详细描述 |

| startdate | 开始时间 |

| enddate | 结束时间 |

| status | 状态 |

| creator | 创建人 |

| created | 创建时间 |

| modified | 最后修改时间 |

| completed | 完成时间 |

| lock_info | 锁定内容 |

| locker | 锁定人 |

| workitem_type_id | 迭代类别 |

| plan_app_id | 计划应用ID |

## #迭代状态(status)字段说明

### #注：自定义状态可以直接传中文字符

| 字段值 | 状态名 |

| --- | --- |

| open | 开启 |

| done | 已关闭 |

      ←
      [获取迭代自定义字段配置](/document/api-doc/API文档/api_reference/iteration/get_iteration_custom_fields_settings.html) [获取迭代数量](/document/api-doc/API文档/api_reference/iteration/get_iterations_count.html)
      →
    
