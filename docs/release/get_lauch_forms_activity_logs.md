# 获取发布评审日志

> **来源**: [https://open.tapd.cn/document/api-doc/API文档/api_reference/release/get_lauch_forms_activity_logs.html](https://open.tapd.cn/document/api-doc/API文档/api_reference/release/get_lauch_forms_activity_logs.html)  
> **获取时间**: 2026-03-10 15:21:24

---

# 开放平台文档

- SDK 方法名nodeJspythongolang

- 获取发布评审日志curl 使用 Basic Auth 鉴权调用示例返回结果

- nodeJs

- python

- golang

- curl 使用 Basic Auth 鉴权调用示例

- 返回结果

# #说明

获取发布评审日志(评审过程的步骤和说明)

# #url

`https://api.tapd.cn/launch_forms/get_activity_logs`

# #支持格式

JSON/XML（默认JSON格式）

# #HTTP请求方式

GET

# #请求数限制

默认返回所有

# #请求参数

| 字段名 | 必选 | 类型及范围 | 说明 | 特殊规则 |

| --- | --- | --- | --- | --- |

| workspace_id | 是 | integer | 项目ID |  |

| form_id | 是 | integer | 发布评审ID |  |

# #调用示例及返回结果

## #获取发布评审日志

### #curl 使用 Basic Auth 鉴权调用示例

`curl -u 'api_user:api_password' 'https://api.tapd.cn/launch_forms/get_activity_logs?workspace_id=10104801&form_id=1010104801079777231'`

### #返回结果

```
{
    "status": 1,
    "data": [
        {
            "LaunchChange": {
                "id": "1010104801083909701",
                "workspace_id": "10104801",
                "type": "signing",
                "form_id": "1010104801079777231",
                "activity_form_id": null,
                "field": "sign",
                "old_value": "signing",
                "new_value": {
                    "comment": "同意 【通过企业微信快速审批】",
                    "result": "sign_agree"
                },
                "created_by": "v_xuanfang",
                "created": "2023-07-13 15:13:34",
                "operation": "sign_agree"
            }
        },
        {
            "LaunchChange": {
                "id": "1010104801083908923",
                "workspace_id": "10104801",
                "type": "auditing",
                "form_id": "1010104801079777231",
                "activity_form_id": "1010104801067750287",
                "field": "项目经理评审",
                "old_value": null,
                "new_value": {
                    "activity": {
                        "id": "1010104801067750287",
                        "comment": "2111",
                        "conclusion": "audit_absolutely",
                        "factors_total_value": 0,
                        "factors_pass_value": 0,
                        "factors_passed_rate": 100,
                        "audited": "2023-07-13  10:41:23",
                        "is_audited": true,
                        "audited_by": "v_xuanfang",
                        "workspace_id": "10104801"
                    },
                    "factor_result": []
                },
                "created_by": "v_xuanfang",
                "created": "2023-07-13 10:41:23",
                "operation": "audit_absolutely"
            }
        },
        {
            "LaunchChange": {
                "id": "1010104801083448609",
                "workspace_id": "10104801",
                "type": "initial",
                "form_id": "1010104801079777231",
                "activity_form_id": null,
                "field": "initialization",
                "old_value": null,
                "new_value": null,
                "created_by": "v_xuanfang",
                "created": "2022-09-08 17:27:34",
                "operation": "initialization"
            }
        }
    ],
    "info": "success"
}

```

# #返回字段说明

| 字段 | 说明 |

| --- | --- |

| id | 评审日志记录ID |

| workspace_id | 所属项目ID |

| type | 类型 |

| form_id | 评审单ID |

| activity_form_id | 发布评审活动ID |

| factor_result | 评审要素 |

| field | 字段名 |

| old_value | 变更前 |

| new_value | 变更后 |

| created_by | 创建人 |

| created | 创建时间 |

| operation | 流程状态 |

# #factor_result字段说明

| 字段 | 说明 |

| --- | --- |

| 评审要素ID | 评审结果取值（factor_y:是，factor_n:否，factor_inesstional:不涉及） |

      ←
      [获取发布评审模板](/document/api-doc/API文档/api_reference/release/get_launch_forms_templates.html) [获取TAPD对象和Git分支的关联关系](/document/api-doc/API文档/api_reference/source/get_branch_object.html)
      →
    
