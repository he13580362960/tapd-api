# 获取发布评审数量接口

> **来源**: [https://open.tapd.cn/document/api-doc/API文档/api_reference/release/get_launch_forms_count.html](https://open.tapd.cn/document/api-doc/API文档/api_reference/release/get_launch_forms_count.html)  
> **获取时间**: 2026-03-10 15:21:25

---

# 开放平台文档

- SDK 方法名nodeJspythongolang

- 获取项目下发布评审数量curl 调用示例返回结果

- nodeJs

- python

- golang

- curl 调用示例

- 返回结果

# #说明

计算符合查询条件的发布评审数量并返回

# #url

`https://api.tapd.cn/launch_forms/count`

# #支持格式

JSON/XML（默认JSON格式）

# #HTTP请求方式

GET

# #请求数限制

只返回发布评审数量

# #请求参数

| 字段名 | 必选 | 类型及范围 | 说明 | 特殊规则 |

| --- | --- | --- | --- | --- |

| workspace_id | 是 | integer | 项目ID |  |

| id | 否 | integer | 发布评审ID |  |

| creator | 否 | string | 创建人 |  |

| created | 否 | datetime | 创建时间 | 支持时间查询 |

| title | 否 | string | 标题 |  |

| status | 否 | string | 状态 |  |

| version_type | 否 | string | 版本类型 |  |

| baseline | 否 | string | 基线 |  |

| release_model | 否 | string | 发布模块 |  |

| roadmap_version | 否 | string | 路标版本 |  |

| release_type | 否 | string | 发布类型 |  |

| change_type | 否 | string | 变更类型 |  |

| signed_by | 否 | string | 签发人 |  |

| archived_by | 否 | string | 发布确认人 |  |

| cc | 否 | string | 抄送人 |  |

| change_notifier | 否 | string | 变更通知人 |  |

| limit | 否 | integer | 设置返回数量限制，默认为30 |  |

| page | 否 | integer | 返回当前数量限制下第N页的数据，默认为1（第一页） |  |

| fields | 否 | string | 设置获取的字段，多个字段间以','逗号隔开 |  |

# #调用示例及返回结果

## #获取项目下发布评审数量

### #curl 调用示例

`curl -u 'api_user:api_password' 'https://api.tapd.cn/launch_forms/count?workspace_id=20003271'`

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
      [创建发布评审依据](/document/api-doc/API文档/api_reference/release/add_launch_accessories.html) [获取发布评审自定义字段](/document/api-doc/API文档/api_reference/release/get_launch_forms_custom_fields_settings.html)
      →
    
