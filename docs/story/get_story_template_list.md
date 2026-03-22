# 获取需求模板列表

> **来源**: [https://open.tapd.cn/document/api-doc/API文档/api_reference/story/get_story_template_list.html](https://open.tapd.cn/document/api-doc/API文档/api_reference/story/get_story_template_list.html)  
> **获取时间**: 2026-03-10 15:19:40

---

# 开放平台文档

- SDK 方法名nodeJspythongolang

- 返回结果

- 需求模板重要字段说明

- nodeJs

- python

- golang

# #说明

返回符合查询条件的所有需求模板

# #url

`https://api.tapd.cn/stories/template_list`

# #支持格式

JSON/XML（默认JSON格式）

# #HTTP请求方式

GET

# #请求数限制

默认返回所有需求模板

# #请求参数

| 字段名 | 必选 | 类型及范围 | 说明 | 特殊规则 |

| --- | --- | --- | --- | --- |

| workspace_id | 是 | integer | 项目ID |  |

| workitem_type_id | 否 | integer | 需求类别ID |  |

# #调用示例及返回结果

`curl -u 'api_user:api_password' 'https://api.tapd.cn/stories/template_list?workspace_id=10104801'`

## #返回结果

```
{
    "status": 1,
    "data": [
        {
            "WorkitemTemplate": {
                "id": "1010104801000002561",
                "name": "系统默认模板",
                "description": "系统自动创建xxx",
                "sort": "1",
                "default": "1",
                "creator": "SYSTEM",
                "editor_type": "1"
            }
        },
        {
            "WorkitemTemplate": {
                "id": "1010104801000068641",
                "name": "创建需求模板",
                "description": "QQ",
                "sort": "1",
                "default": "0",
                "creator": "v_xuanfang",
                "editor_type": "1"
            }
        }
    ],
    "info": "success"
}

```

# #需求模板字段说明

## #需求模板重要字段说明

| 字段 | 说明 |

| --- | --- |

| workspace_id | 项目ID |

| id | 模板ID |

| name | 标题 |

| description | 详细描述 |

| default | 是否启用 |

| creator | 提交人 |

| editor_type | 详细描述类型 |

      ←
      [获取需求所有字段的中英文](/document/api-doc/API文档/api_reference/story/get_story_fields_lable.html) [获取需求模板字段](/document/api-doc/API文档/api_reference/story/get_default_story_template.html)
      →
    
