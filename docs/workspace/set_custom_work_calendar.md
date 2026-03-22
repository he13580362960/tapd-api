# 设置自定义工作日历

> **来源**: [https://open.tapd.cn/document/api-doc/API文档/api_reference/workspace/set_custom_work_calendar.html](https://open.tapd.cn/document/api-doc/API文档/api_reference/workspace/set_custom_work_calendar.html)  
> **获取时间**: 2026-03-10 15:22:02

---

# 说明 | 开放平台文档

# #说明

设置自定义工作日历

# #url

`https://api.tapd.cn/workspaces/set_custom_work_calendar`

# #支持格式

JSON/XML（默认JSON格式）

# #HTTP请求方式

POST

# #请求数限制

一次插入一条数据

# #请求参数

| 字段名 | 必选 | 类型及范围 | 说明 |

| --- | --- | --- | --- |

| workspace_id | 是 | integer | 项目ID |

| year | 是 | string | 年 |

| weekdays | 否 | array | 表示周几，赋值范围为1-7，传入的值代表设置周几为工作日（如果不传默认周一到周五为工作日） |

| holidays | 否 | array | 假日（在weekdays的基础上，设置哪天为额外的节假日） |

| workdays | 否 | array | 工作日 (在weekdays的基础上，设置哪天为额外的工作日） |

# #调用示例及返回结果

## #设置自定义工作日历

### #curl 使用 Basic Auth 鉴权调用示例

`curl -u 'api_user:api_password' -d 'workspace_id=48464494&year=2025&week=[1,2,3,4,5]&holidays=[“2025-01-01”]&workdays=[“2025-01-04”]' 'https://api.tapd.cn/workspaces/set_custom_work_calendar'`

### #返回结果

```
{
    "status": 1,
    "data": {
        "success": true
    },
    "info": "success"
}

```

      ←
      [获取项目文档](/document/api-doc/API文档/api_reference/workspace/get_workspace_documents.html) [设置启用工作日历](/document/api-doc/API文档/api_reference/workspace/enable_work_calendar.html)
      →
    
