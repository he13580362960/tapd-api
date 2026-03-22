# 获取测试计划数量

> **来源**: [https://open.tapd.cn/document/api-doc/API文档/api_reference/tcase/get_test_plans_count.html](https://open.tapd.cn/document/api-doc/API文档/api_reference/tcase/get_test_plans_count.html)  
> **获取时间**: 2026-03-10 15:21:14

---

# 说明 | 开放平台文档

# #说明

计算符合查询条件的测试计划数量并返回

## #SDK 方法名

nodeJs:

[SDK使用方式(opens new window)](https://open.tapd.cn/document/api-doc/SDK/node-README.html)

[插件中使用SDK](/document/plugin-doc/learning/api-and-security/index.html)

方法名::

```
getTestPlansCount

```

# #url

`https://api.tapd.cn/test_plans/count`

# #支持格式

JSON/XML（默认JSON格式）

# #HTTP请求方式

GET

# #请求数限制

只返回评论数量

# #请求参数

| 字段名 | 必选 | 类型及范围 | 说明 |

| --- | --- | --- | --- |

| name | 否 | string | 测试计划标题 |

| description | 否 | string | 测试计划详细描述 |

| workspace_id | 是 | integer | 项目ID |

| creator | 否 | string | 创建人 |

| modifier | 否 | string | 修改人 |

| owner | 否 | string | 测试计划负责人 |

| start_date | 否 | date | 预计开始 |

| end_date | 否 | date | 预计结束 |

| iteration_id | 否 | integer | 关联迭代的ID |

| version | 否 | string | 版本号 |

| type | 否 | float | 测试类型 |

| status | 否 | string | 状态，默认开启，值为open |

# #调用示例及返回结果

### #curl 使用 Basic Auth 鉴权调用示例

`curl -u 'api_user:api_password' 'https://api.tapd.cn/test_plans/count?workspace_id=10104801'`

### #返回结果

```
{
    "status": 1,
    "data": {
        "count": 4
    },
    "info": "success"
}

```

      ←
      [获取迭代下测试计划](/document/api-doc/API文档/api_reference/tcase/get_by_iteration_id.html) [测试用例移出测试计划](/document/api-doc/API文档/api_reference/tcase/remove_tcase_instance.html)
      →
    
