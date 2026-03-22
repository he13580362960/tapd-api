# 解除测试计划和需求关联关系

> **来源**: [https://open.tapd.cn/document/api-doc/API文档/api_reference/tcase/delete_story_relation.html](https://open.tapd.cn/document/api-doc/API文档/api_reference/tcase/delete_story_relation.html)  
> **获取时间**: 2026-03-10 15:21:00

---

# 说明 | 开放平台文档

# #说明

解除测试计划和需求关联关系

## #SDK 方法名

nodeJs:

[SDK使用方式(opens new window)](https://open.tapd.cn/document/api-doc/SDK/node-README.html)

[插件中使用SDK](/document/plugin-doc/learning/api-and-security/index.html)

方法名::

```
deleteStoryRelation

```

# #url

`https://api.tapd.cn/test_plans/delete_story_relation`

# #支持格式

JSON/XML（默认JSON格式）

# #HTTP请求方式

POST

# #请求数限制

一次最多解除10条需求关联关系

# #请求参数

| 字段名 | 必选 | 类型及范围 | 说明 | 特殊规则 |

| --- | --- | --- | --- | --- |

| plan_id | 是 | integer | 测试计划ID |  |

| workspace_id | 是 | integer | 项目ID |  |

| story_ids | 是 | integer | 要关联或解除关联的需求ID,最多不超过10条，多个需求ID之间用,分割 |  |

| creator | 是 | string | 操作人 |  |

# #调用示例及返回结果

## #解除测试计划和需求关联关系

### #curl 使用 Basic Auth 鉴权调用示例

`curl -u 'api_user:api_password' -d 'plan_id=1010158231077224799&workspace_id=10158231&story_ids=123123123&creator=peter' 'https://api.tapd.cn/test_plans/delete_story_relation'`

### #返回结果

```
{
    "status": 1,
    "data": [],
    "info": "delete plan story relation success"
}

```

      ←
      [创建测试计划和测试用例关联关系](/document/api-doc/API文档/api_reference/tcase/create_tcase_relation.html) [解除测试用例关联并移出测试计划](/document/api-doc/API文档/api_reference/tcase/delete_tcase_story_relation.html)
      →
    
