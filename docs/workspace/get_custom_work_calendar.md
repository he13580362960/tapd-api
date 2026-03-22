# 获取自定义工作日历详情

> **来源**: [https://open.tapd.cn/document/api-doc/API文档/api_reference/workspace/get_custom_work_calendar.html](https://open.tapd.cn/document/api-doc/API文档/api_reference/workspace/get_custom_work_calendar.html)  
> **获取时间**: 2026-03-10 15:22:04

---

# 说明 | 开放平台文档

# #说明

获取自定义工作日历详情

# #url

`https://api.tapd.cn/workspaces/get_custom_work_calendar`

# #支持格式

JSON/XML（默认JSON格式）

# #HTTP请求方式

GET

# #请求参数

| 字段名 | 必选 | 类型及范围 | 说明 |

| --- | --- | --- | --- |

| workspace_id | 是 | integer | 项目id |

| year | 是 | string | 表示哪一年 |

# #调用示例及返回结果

## #获取自定义工作日历详情

### #curl 使用 Basic Auth 鉴权调用示例

`curl -u 'api_user:api_password' 'https://api.tapd.cn/workspaces/get_custom_work_calendar?workspace_id=48464494&year=2025'`

### #返回结果

```
{
    "status": 1,
    "data": {
        "weekdays": [
            "1",
            "2",
            "3",
            "4",
            "5",
            "6",
            "7"
        ],
        "holidays": [
            "2025-01-01"
        ],
        "workdays": [
            "2025-01-02",
            "2025-01-03",
            "2025-01-04"
        ]
    },
    "info": "success"
}

```

# #返回字段说明

| 字段 | 说明 |

| --- | --- |

| weekdays | 所设置的一周内的哪些天 |

| holidays | 假日 |

| workdays | 工作日 |

      ←
      [设置启用工作日历](/document/api-doc/API文档/api_reference/workspace/enable_work_calendar.html) [获取工作日历设置列表及启用选项](/document/api-doc/API文档/api_reference/workspace/get_work_calendar_settings.html)
      →
    
