# 获取回收站的任务

> **来源**: [https://open.tapd.cn/document/api-doc/API文档/api_reference/task/get_removed_tasks.html](https://open.tapd.cn/document/api-doc/API文档/api_reference/task/get_removed_tasks.html)  
> **获取时间**: 2026-03-10 15:20:53

---

# 开放平台文档

- SDK 方法名nodeJspythongolangcurl 使用 Basic Auth 鉴权调用示例返回结果

- 回收站重要字段说明

- nodeJs

- python

- golang

- curl 使用 Basic Auth 鉴权调用示例

- 返回结果

# #说明

返回符合查询条件的所有回收站中的任务

# #url

`https://api.tapd.cn/tasks/get_removed_tasks`

# #支持格式

JSON/XML（默认JSON格式）

# #HTTP请求方式

GET

# #请求数限制

默认返回 30 条。可通过传 limit 参数设置，最大取 200。也可以传 page 参数翻页

# #请求参数

| 字段名 | 必选 | 类型及范围 | 说明 | 特殊规则 |

| --- | --- | --- | --- | --- |

| workspace_id | 是 | integer | 项目ID |  |

| id | 否 | integer | 任务ID |  |

| creator | 否 | string | 创建人 |  |

| created | 否 | date | 创建时间 |  |

| modified | 否 | date | 删除时间 |  |

| limit | 否 | integer | 设置返回数量限制，默认为30 |  |

| page | 否 | integer | 返回当前数量限制下第N页的数据，默认为1（第一页） |  |

# #调用示例及返回结果

### #curl 使用 Basic Auth 鉴权调用示例

`curl -u 'api_user:api_password' 'https://api.tapd.cn/tasks/get_removed_tasks?workspace_id=10104801'`

### #返回结果

```
{
    "status": 1,
    "data": [
        {
            "RemovedTask": {
                "id": "1010104801500594529",
                "name": "sfgsdfg",
                "creator": "anyechen",
                "created": "2018-05-18 11:19:54",
                "operation_user": "anyechen",
                "modified": "2019-06-04 21:21:43"
            }
        },
        {
            "RemovedTask": {
                "id": "1010104801500595787",
                "name": "task2",
                "creator": "anyechen",
                "created": "2018-08-27 17:25:50",
                "operation_user": "anyechen",
                "modified": "2019-06-04 21:22:48"
            }
        },
        {
            "RemovedTask": {
                "id": "1010104801500605567",
                "name": "task_with_story_id",
                "creator": "anyechen",
                "created": "2020-03-17 16:14:46",
                "operation_user": "v_xuanfang",
                "modified": "2021-09-15 10:19:06"
            }
        },
        {
            "RemovedTask": {
                "id": "1010104801854779185",
                "name": "对对对",
                "creator": "v_xuanfang",
                "created": "2020-07-28 10:57:52",
                "operation_user": "v_xuanfang",
                "modified": "2021-09-15 10:19:06"
            }
        }
    ],
    "info": "success"
}

```

# #回收站字段说明

## #回收站重要字段说明

| 字段 | 说明 |

| --- | --- |

| id | 任务ID |

| name | 标题 |

| creator | 创建人 |

| created | 创建时间 |

| operation_user | 删除人 |

| modified | 删除时间 |

      ←
      [更新任务](/document/api-doc/API文档/api_reference/task/update_task.html) [获取视图对应的任务列表](/document/api-doc/API文档/api_reference/task/get_tasks_by_view_conf_id.html)
      →
    
