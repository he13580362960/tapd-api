# 解除测试用例关联并移出测试计划

> **来源**: [https://open.tapd.cn/document/api-doc/API文档/api_reference/tcase/delete_tcase_story_relation.html](https://open.tapd.cn/document/api-doc/API文档/api_reference/tcase/delete_tcase_story_relation.html)  
> **获取时间**: 2026-03-10 15:21:01

---

# 说明 | 开放平台文档

# #说明

将测试用例移出测试计划，同时解除测试用例和需求的关联关系

## #SDK 方法名

nodeJs:

[SDK使用方式(opens new window)](https://open.tapd.cn/document/api-doc/SDK/node-README.html)

[插件中使用SDK](/document/plugin-doc/learning/api-and-security/index.html)

方法名::

```
deleteTcaseStoryRelation

```

# #url

`https://api.tapd.cn/tcase_instance/delete_tcase_story_relation`

# #支持格式

JSON/XML（默认JSON格式）

# #HTTP请求方式

POST

# #请求数限制

支持批量移出测试用例

# #请求参数

| 字段名 | 必选 | 类型及范围 | 说明 | 特殊规则 |

| --- | --- | --- | --- | --- |

| workspace_id | 是 | integer | 项目ID |  |

| story_id | 是 | integer | 需求ID |  |

| tcase_id | 是 | integer | 测试用例ID |  |

| test_plan_id | 是 | integer | 测试计划ID |  |

# #调用示例及返回结果

## #将测试用例移出测试计划，同时解除测试用例和需求的关联关系

### #curl 使用 Basic Auth 鉴权调用示例

`curl -u 'api_user:api_password' -d 'workspace_id=10158231&story_id=1020357849500705291&tcase_id=1020357849077231363&test_plan_id=1020357849000015397' 'https://api.tapd.cn/tcase_instance/delete_tcase_story_relation'`

### #返回结果

```
{
    "status": 1,
    "data": true,
    "info": "success"
}

```

      ←
      [解除测试计划和需求关联关系](/document/api-doc/API文档/api_reference/tcase/delete_story_relation.html) [执行测试用例](/document/api-doc/API文档/api_reference/tcase/execute_tcase_instance.html)
      →
    
