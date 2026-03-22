# 获取工作流流转细则

> **来源**: [https://open.tapd.cn/document/api-doc/API文档/api_reference/workflow/get_workflow_all_transitions.html](https://open.tapd.cn/document/api-doc/API文档/api_reference/workflow/get_workflow_all_transitions.html)  
> **获取时间**: 2026-03-10 15:22:09

---

# 开放平台文档

- SDK 方法名nodeJspythongolang

- 获取项目缺陷工作流curl 使用 Basic Auth 鉴权调用示例返回结果

- appendfield字段说明

- default_value字段说明

- 并行工作流说明

- nodeJs

- python

- golang

- curl 使用 Basic Auth 鉴权调用示例

- 返回结果

# #说明

获取工作流流转细则

# #url

`https://api.tapd.cn/workflows/all_transitions`

# #支持格式

JSON/XML（默认JSON格式）

# #HTTP请求方式

GET

# #请求数限制

一次只能获取一个项目的工作流流转细则

# #请求参数

| 字段名 | 必选 | 类型及范围 | 说明 | 特殊规则 |

| --- | --- | --- | --- | --- |

| workspace_id | 是 | integer | 项目ID |  |

| system | 是 | string | 系统名。取 bug （缺陷的）或者 story（需求的） |  |

| workitem_type_id | 否 | integer | 需求类别 |  |

# #调用示例及返回结果

## #获取项目缺陷工作流

### #curl 使用 Basic Auth 鉴权调用示例

`curl -u 'api_user:api_password' 'https://api.tapd.cn/workflows/all_transitions?system=bug&workspace_id=10104801'`

### #返回结果

```
{
    "status": 1,
    "data": {
            "Name": "start-new",
            "StepPrevious": "start",
            "StepNext": "new",
            "Appendfield": [
                {
                    "DBModel": "Bug",
                    "FieldName": "BugStoryRelation_relative_id",
                    "Notnull": "yes",
                    "Sort": "2"
                },
                {
                    "DBModel": "Bug",
                    "FieldName": "begin",
                    "Notnull": "yes",
                    "Sort": "3"
                },
                {
                    "DBModel": "Bug",
                    "FieldName": "due",
                    "Notnull": "yes",
                    "Sort": "4"
                },
                {
                    "DBModel": "Bug",
                    "FieldName": "current_owner",
                    "Notnull": "yes",
                    "Sort": "1"
                },
                {
                    "DBModel": "Bug",
                    "FieldName": "module",
                    "Notnull": "yes",
                    "Sort": "8"
                },
                {
                    "DBModel": "Bug",
                    "FieldName": "priority",
                    "Notnull": "yes",
                    "Sort": "10"
                },
                {
                    "DBModel": "Bug",
                    "FieldName": "severity",
                    "Notnull": "yes",
                    "Sort": "11"
                },
                {
                    "DBModel": "Bug",
                    "FieldName": "version_report",
                    "Notnull": "yes",
                    "Sort": "12"
                }
            ]
        },
        {
            "Name": "new-new",
            "StepPrevious": "new",
            "StepNext": "new",
            "Inform": [
                {
                    "InformType": "RTX",
                    "InformId": "1716"
                },
                {
                    "InformType": "Email",
                    "InformId": "1717"
                }
            ],
            "Appendfield": [
                {
                    "DBModel": "Bug",
                    "FieldName": "remarks",
                    "Notnull": "yes",
                    "Sort": "1",
                    "DefaultValue": [
                        {
                            "Type": "default_value",
                            "Value": ""
                        }
                    ]
                },
                {
                    "DBModel": "Bug",
                    "FieldName": "current_owner",
                    "Notnull": "yes",
                    "Sort": "2",
                    "DefaultValue": [
                        {
                            "Type": "record_value",
                            "DBModel": "Bug",
                            "Field": "current_owner"
                        }
                    ]
                }
            ]
        },
        {
            "Name": "new-in_progress",
            "StepPrevious": "new",
            "StepNext": "in_progress",
            "Inform": [
                {
                    "InformType": "RTX",
                    "InformId": "1703"
                },
                {
                    "InformType": "Email",
                    "InformId": "1715"
                }
            ],
            "Appendfield": [
                {
                    "DBModel": "Bug",
                    "FieldName": "remarks",
                    "Notnull": "no",
                    "Sort": "1",
                    "DefaultValue": [
                        {
                            "Type": "default_value",
                            "Value": ""
                        }
                    ]
                },
                {
                    "DBModel": "Bug",
                    "FieldName": "current_owner",
                    "Notnull": "yes",
                    "Sort": "2",
                    "DefaultValue": [
                        {
                            "Type": "record_value",
                            "DBModel": "Bug",
                            "Field": "current_owner"
                        }
                    ]
                },
                {
                    "DBModel": "Bug",
                    "FieldName": "de",
                    "Notnull": "yes",
                    "Sort": "3",
                    "DefaultValue": [
                        {
                            "Type": "record_value",
                            "DBModel": "Bug",
                            "Field": "current_owner"
                        }
                    ]
                },
                {
                    "DBModel": "Bug",
                    "FieldName": "auditer",
                    "Notnull": "yes",
                    "Sort": "4",
                    "DefaultValue": [
                        {
                            "Type": "record_value",
                            "DBModel": "Bug",
                            "Field": "reporter"
                        }
                    ]
                }
            ]
        },
    "info": "success"
}

```

# #返回字段说明

| 字段 | 说明 |

| --- | --- |

| Name | 状态（步骤）流转名称 |

| StepPrevious | 当前状态（步骤） |

| StepNext | 目标状态（步骤） |

| Appendfield | 状态（步骤）流转时需要补充的附加字段 |

| AuthorizedUser | 状态（步骤）流转权限设置 |

## #appendfield字段说明

| 字段 | 说明 |

| --- | --- |

| FieldName | 字段名称，用于系统后台保存 |

| Notnull | 是否必填 |

| Sort | 显示排序号 |

| default_value | 默认值设置 |

## #default_value字段说明

| 字段 | 说明 |

| --- | --- |

| Type | 默认值类型 |

| Field | 对应系统字段 |

## #并行工作流说明

并行工作流中，节点操作只需要完成。StepPrevious 与 StepNext 相同的配置为完成操作需要补充的附加字段和流转权限配置

      ←
      [项目集批量关联/取消关联业务对象](/document/api-doc/API文档/api_reference/program/program_bind_entities.html) [获取工作流结束状态](/document/api-doc/API文档/api_reference/workflow/get_workflow_last_steps.html)
      →
    
