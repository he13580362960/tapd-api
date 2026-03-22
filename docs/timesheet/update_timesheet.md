# 更新工时花费

> **来源**: [https://open.tapd.cn/document/api-doc/API文档/api_reference/timesheet/update_timesheet.html](https://open.tapd.cn/document/api-doc/API文档/api_reference/timesheet/update_timesheet.html)  
> **获取时间**: 2026-03-10 15:21:51

---

# 开放平台文档

- SDK 方法名nodeJspythongolang

- 更新工时花费记录ID为 1010158231001169003 的花费成为 5curl 使用 Basic Auth 鉴权调用示例返回结果

- 花费工时重要字段说明

- nodeJs

- python

- golang

- curl 使用 Basic Auth 鉴权调用示例

- 返回结果

# #说明

更新花费工时，返回花费工时更新后的数据

# #url

`https://api.tapd.cn/timesheets`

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

| timespent | 否 | string | 花费工时 |

| timeremain | 否 | string | 剩余工时 |

| workspace_id | 是 | integer | 项目ID |

| memo | 否 | string | 花费描述 |

# #调用示例及返回结果

## #更新工时花费记录ID为 1010158231001169003 的花费成为 5

### #curl 使用 Basic Auth 鉴权调用示例

`curl -u 'api_user:api_password' -d 'id=1010158231001169003&timespent=3&workspace_id=10158231' 'https://api.tapd.cn/timesheets'`

### #返回结果

```
{
    "status": 1,
    "data": {
        "Timesheet": {
            "id": "1010158231001169003",
            "entity_type": "story",
            "entity_id": "1010158231500709717",
            "timespent": "3",
            "spentdate": "2020-05-05",
            "owner": "anyechen",
            "created": "2020-05-06 22:08:35",
            "workspace_id": "10158231",
            "memo": "hey"
        }
    },
    "info": "success"
}

```

# #花费工时字段说明

## #花费工时重要字段说明

| 字段 | 说明 |

| --- | --- |

| id | id |

| entity_type | 对象类型，如story、task等 |

| entity_id | 对象ID |

| timespent | 花费工时 |

| timeremain | 剩余工时 |

| spentdate | 花费日期 |

      ←
      [获取工时花费的数量](/document/api-doc/API文档/api_reference/timesheet/get_timesheets_count.html) [删除工时花费](/document/api-doc/API文档/api_reference/timesheet/delete_timesheets.html)
      →
    
