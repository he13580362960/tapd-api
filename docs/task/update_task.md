# 更新任务

> **来源**: [https://open.tapd.cn/document/api-doc/API文档/api_reference/task/update_task.html](https://open.tapd.cn/document/api-doc/API文档/api_reference/task/update_task.html)  
> **获取时间**: 2026-03-10 15:20:52

---

# 说明 | 开放平台文档

# #说明

更新任务，返回任务更新后的数据

## #SDK 方法名

nodeJs:

[SDK使用方式(opens new window)](https://open.tapd.cn/document/api-doc/SDK/node-README.html)

[插件中使用SDK](/document/plugin-doc/learning/api-and-security/index.html)

方法名::

```
updateTask

```

# #url

`https://api.tapd.cn/tasks`

# #支持格式

JSON/XML（默认JSON格式）

# #HTTP请求方式

POST

# #请求数限制

每次只允许更新一条数据

# #请求参数

| 字段名 | 必选 | 类型及范围 | 说明 |

| --- | --- | --- | --- |

| id | 是 | integer | id |

| workspace_id | 是 | integer | 项目ID |

| name | 否 | string | 任务标题 |

| description | 否 | string | 任务详细描述 |

| creator | 否 | string | 创建人 |

| status | 否 | string | 状态 |

| owner | 否 | string | 任务当前处理人 |

| current_user | 否 | string | 操作人 |

| cc | 否 | string | 抄送人 |

| begin | 否 | date | 预计开始 |

| due | 否 | date | 预计结束 |

| story_id | 否 | integer | 关联需求的ID |

| iteration_id | 否 | integer | 所属迭代的ID |

| priority | 否 | string | 优先级 |

| priority | 否 | string | 优先级。为了兼容自定义优先级，请使用 priority_label 字段，详情参考：如何兼容自定义优先级 |

| priority_label | 否 | string | 优先级。推荐使用这个字段 |

| effort | 否 | string | 预估工时 |

| auto_complete_effort | 否 | integer | 是否自动补齐工时，取1时，并且状态流转到 done，就补齐 |

| label | 否 | string | 标签，标签不存在时将自动创建，多个以英文坚线分格 |

| cus_{$自定义字段别名} | 否 | string | 自定义字段值，参数名会由后台自动转义为custom_field_*，如：cus_这是一个自定义字段的名称 |

| custom_field_* | 否 | string或者integer | 自定义字段参数，具体字段名通过接口获取任务自定义字段配置获取 |

# #调用示例及返回结果

## #更新任务 1010158231500600385 的状态到 已完成（done）

### #curl 使用 Basic Auth 鉴权调用示例

`curl -u 'api_user:api_password' -d 'current_user=anyechen;&id=1010158231500600385&status=done&workspace_id=10158231' 'https://api.tapd.cn/tasks'`

### #返回结果

```
{
    "status": 1,
    "data": {
        "Task": {
            "id": "1010158231500600385",
            "name": "检查数据库",
            "description": " ",
            "workspace_id": "10158231",
            "creator": "anyechen",
            "created": "2019-06-27 10:19:30",
            "modified": "2019-06-27 11:05:27",
            "status": "done",
            "owner": null,
            "cc": null,
            "begin": null,
            "due": null,
            "story_id": "0",
            "iteration_id": "0",
            "priority": "",
            "progress": "0",
            "completed": "2019-06-27 11:05:26",
            "effort_completed": "0",
            "exceed": "0",
            "remain": "0",
            "effort": "0",
            "label": "阻塞|延期",
            "cus_自定义字段的名称": "custom_field_value",
            "custom_field_one": null,
            "custom_field_two": null,
            "custom_field_three": null,
            "custom_field_four": null,
            "custom_field_five": null,
            "custom_field_six": null,
            "custom_field_seven": null,
            "custom_field_eight": null
        }
    },
    "info": "success"
}

```

# #任务字段说明

## #任务重要字段说明

| 字段 | 说明 |

| --- | --- |

| id | id |

| name | 任务标题 |

| description | 任务详细描述 |

| workspace_id | 项目ID |

| creator | 创建人 |

| created | 创建时间 |

| modified | 最后修改时间 |

| status | 状态 |

| owner | 任务当前处理人 |

| cc | 抄送人 |

| begin | 预计开始 |

| due | 预计结束 |

| story_id | 关联需求的ID |

| iteration_id | 所属迭代的ID |

| priority | 优先级 |

| priority_label | 优先级 |

| progress | 进度 |

| completed | 完成时间 |

| effort_completed | 完成工时 |

| exceed | 超出工时 |

| remain | 剩余工时 |

| effort | 预估工时 |

## #任务状态(status)取值字段说明

| 取值 | 字面值 |

| --- | --- |

| open | 未开始 |

| progressing | 进行中 |

| done | 已完成 |

## #任务优先级(priority)取值字段说明

为了兼容自定义优先级，`请使用 priority_label 字段`，详情参考：[如何兼容自定义优先级](/document/api-doc/API文档/subject/custom_priority/) 。`下面取值将不再使用`。

| 取值 | 字面值 |

| --- | --- |

| 4 | High |

| 3 | Middle |

| 2 | Low |

| 1 | Nice To Have |

      ←
      [获取任务数量](/document/api-doc/API文档/api_reference/task/get_tasks_count.html) [获取回收站下的任务](/document/api-doc/API文档/api_reference/task/get_removed_tasks.html)
      →
    
