# 设置启用工作日历

> **来源**: [https://open.tapd.cn/document/api-doc/API文档/api_reference/workspace/enable_work_calendar.html](https://open.tapd.cn/document/api-doc/API文档/api_reference/workspace/enable_work_calendar.html)  
> **获取时间**: 2026-03-10 15:22:03

---

# 说明 | 开放平台文档

# #说明

设置启用工作日历

# #url

`https://api.tapd.cn/workspaces/enable_work_calendar`

# #支持格式

JSON/XML（默认JSON格式）

# #HTTP请求方式

POST

# #请求数限制

一次只能启用一个项目下的工作日历

# #请求参数

| 字段名 | 必选 | 类型及范围 | 说明 |

| --- | --- | --- | --- |

| workspace_id | 是 | integer | 项目ID |

| type | 是 | string | 启用类型。可选范围system或custom |

# #调用示例及返回结果

## #设置启用工作日历

### #curl 使用 Basic Auth 鉴权调用示例

`curl -u "api_user:api_password" -d 'workspace_id=48464494&type=system' 'https://api.tapd.cn/workspaces/enable_work_calendar'`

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
      [设置自定义工作日历](/document/api-doc/API文档/api_reference/workspace/set_custom_work_calendar.html) [获取自定义工作日历详情](/document/api-doc/API文档/api_reference/workspace/get_custom_work_calendar.html)
      →
    
