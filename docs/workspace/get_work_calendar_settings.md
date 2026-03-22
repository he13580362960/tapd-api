# 获取工作日历设置列表及启用选项

> **来源**: [https://open.tapd.cn/document/api-doc/API文档/api_reference/workspace/get_work_calendar_settings.html](https://open.tapd.cn/document/api-doc/API文档/api_reference/workspace/get_work_calendar_settings.html)  
> **获取时间**: 2026-03-10 15:22:05

---

# 说明 | 开放平台文档

# #说明

获取工作日历设置列表及启用选项

# #url

`https://api.tapd.cn/workspaces/get_work_calendar_settings`

# #支持格式

JSON/XML（默认JSON格式）

# #HTTP请求方式

GET

# #请求参数

| 字段名 | 必选 | 类型及范围 | 说明 |

| --- | --- | --- | --- |

| workspace_id | 是 | integer | 项目id |

# #调用示例及返回结果

## #获取工作日历设置列表及启用选项

### #curl 使用 Basic Auth 鉴权调用示例

`curl -u 'api_user:api_password' 'https://api.tapd.cn/workspaces/get_work_calendar_settings?workspace_id=48464494'`

### #返回结果

```
{
     "status": 1,
    "data": [
        {
            "name": "中国大陆法定工作日",
            "type": "system",
            "enable": true
        },
        {
            "name": "自定义工作日",
            "type": "custom",
            "enable": false
        }
    ],
    "info": "success"
}

```

# #返回字段说明

| 字段 | 说明 |

| --- | --- |

| name | 名称 |

| type | 类型 |

| enable | 是否启用 |

      ←
      [获取自定义工作日历详情](/document/api-doc/API文档/api_reference/workspace/get_custom_work_calendar.html) [通过工作项短id换长id](/document/api-doc/API文档/api_reference/workspace/get_workitems_long_id_by_short_ids.html)
      →
    
