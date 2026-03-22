# 创建需求与测试用例关联关系

> **来源**: [https://open.tapd.cn/document/api-doc/API文档/api_reference/story/create_story_tcase.html](https://open.tapd.cn/document/api-doc/API文档/api_reference/story/create_story_tcase.html)  
> **获取时间**: 2026-03-10 15:19:46

---

# 开放平台文档

- SDK 方法名nodeJspythongolang

- 创建需求与测试用例关联关系curl 使用 Basic Auth 鉴权调用示例返回结果

- nodeJs

- python

- golang

- curl 使用 Basic Auth 鉴权调用示例

- 返回结果

# #说明

创建需求与测试用例关联关系

# #url

`https://api.tapd.cn/stories/add_story_tcase`

# #支持格式

JSON/XML（默认JSON格式）

# #HTTP请求方式

POST

# #请求数限制

- 测试用例支持传多ID，一次不超过20个

# #请求参数

| 字段名 | 必选 | 类型及范围 | 说明 | 特殊规则 |

| --- | --- | --- | --- | --- |

| workspace_id | 是 | integer | 项目ID |  |

| story_id | 是 | integer | 需求ID |  |

| tcase_id | 是 | string | 测试用例ID | 支持传多ID，使用英文逗号 , 分隔，不超过20个 |

# #调用示例及返回结果

## #创建需求与测试用例关联关系

### #curl 使用 Basic Auth 鉴权调用示例

`curl -u 'api_user:api_password' -d 'workspace_id=10104801&story_id=1010104801854919725&tcase_id=1010104801077291609' 'https://api.tapd.cn/stories/add_story_tcase'`

### #返回结果

```
{
    "status": 1,
    "data": {
        "success_id": [
            "1010104801077291609"
        ]
    },
    "info": "success"
}

```

      ←
      [创建需求与缺陷关联关系](/document/api-doc/API文档/api_reference/story/create_story_bug.html) [获取视图对应的需求列表](/document/api-doc/API文档/api_reference/story/get_stories_by_view_conf_id.html)
      →
    
