# 删除工时花费

> **来源**: [https://open.tapd.cn/document/api-doc/API文档/api_reference/timesheet/delete_timesheets.html](https://open.tapd.cn/document/api-doc/API文档/api_reference/timesheet/delete_timesheets.html)  
> **获取时间**: 2026-03-10 15:21:53

---

# 开放平台文档

- SDK 方法名nodeJspythongolang

- 删除工时花费curl 使用 Basic Auth 鉴权调用示例返回结果

- nodeJs

- python

- golang

- curl 使用 Basic Auth 鉴权调用示例

- 返回结果

# #说明

删除工时花费

# #url

`https://api.tapd.cn/timesheets/delete_timesheets`

# #支持格式

JSON/XML（默认JSON格式）

# #HTTP请求方式

POST

# #请求数限制

删除工时花费，一次最多支持删除一百条数据。

# #请求参数

| 字段名 | 必选 | 类型及范围 | 说明 |

| --- | --- | --- | --- |

| entity_type | 是 | string | 对象类型，如story、task、bug等 |

| entity_id | 是 | integer | 对象ID |

| workspace_id | 是 | integer | 项目ID |

| cost_ids | 是 | array | 花费id集合 |

# #调用示例及返回结果

## #删除工时花费

### #curl 使用 Basic Auth 鉴权调用示例

`curl -u 'api_user:api_password' -d 'entity_type=story&entity_id=1148464494001000040&cost_ids[]=1148464494001000097&cost_ids[]=1148464494001000099&workspace_id=48464494' 'https://api.tapd.cn/timesheets/delete_timesheets'`

### #返回结果

```
{
    "status": 1,
    "data": {
        "msg": "delete completed",
        "data": {
            "success": {
                "cost_ids": [
                    "1148464494001000111"
                ],
                "msg": "delete success"
            },
            "failed": [
                {
                    "cost_ids": [
                        "1148464494001000106"
                    ],
                    "msg": "the record does not belong to the specified entity (entity_type:story, entity_id:1148464494001000137)"
                },
                {
                    "cost_ids": [
                        "1148464494001000110",
                        "1148464494001000076",
                        "1141659004001000035",
                        "1141659004001000037"
                    ],
                    "msg": " the record does not exist in workspace 48464494"
                }
            ]
        }
    },
    "info": "success"
}

```

| 字段 | 说明 |

| --- | --- |

| success | 删除成功的记录 |

| failed | 删除失败的记录 |

| cost_ids | 花费id集合 |

| msg | 具体的操作信息 |

      ←
      [更新工时花费](/document/api-doc/API文档/api_reference/timesheet/update_timesheet.html) [获取子项目信息](/document/api-doc/API文档/api_reference/workspace/get_sub_workspaces.html)
      →
    
