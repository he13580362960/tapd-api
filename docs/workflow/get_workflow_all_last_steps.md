# 获取所有结束状态

> **来源**: [https://open.tapd.cn/document/api-doc/API文档/api_reference/workflow/get_workflow_all_last_steps.html](https://open.tapd.cn/document/api-doc/API文档/api_reference/workflow/get_workflow_all_last_steps.html)  
> **获取时间**: 2026-03-10 15:22:11

---

# 说明 | 开放平台文档

# #说明

获取工作流所有结束状态

# #url

`https://api.tapd.cn/workflows/all_last_steps`

# #支持格式

JSON/XML（默认JSON格式）

# #HTTP请求方式

GET

# #请求数限制

一次只能获取一个项目的工作流所有结束状态

# #请求参数

| 字段名 | 必选 | 类型及范围 | 说明 | 特殊规则 |

| --- | --- | --- | --- | --- |

| workspace_id | 是 | integer | 项目ID |  |

| system | 是 | string | 系统名。目前只支持 story（需求的） |  |

| group_key | 否 | string | 分组字段，可选字段 workflow_id(工作流ID) 或 workitem_type_id (需求类别ID) | 默认按workitem_type_id分组 |

| type | 否 | string | 节点类型。默认为 status，返回起始状态。step 返回结束节点，仅并行工作流支持。若需要同时返回结束状态和结束节点，支持数组type[]=status&type[]=step |  |

# #调用示例及返回结果

## #获取项目缺陷工作流结束状态中英文名对应关系

### #curl 使用 Basic Auth 鉴权调用示例

`curl -u 'api_user:api_password' 'https://api.tapd.cn/workflows/all_last_steps?system=story&workspace_id=10104801&group_key=workitem_type_id'`

`curl 'https://api.tapd.cn/workflows/all_last_steps?system=story&workspace_id=10104801&group_key=workitem_type_id&access_token=ACCESS_TOKEN'`

### #返回结果

```
{
  "status": 1,
  "data": {
    "1069990230000187079": {
      "status_70": "已完成",
      "status_69": "未开始"
    },
    "1069990230000131609": {
      "done": "已完成-任务"
    }
  },
  "info": "success"
}

```

# #返回字段说明

| 字段 | 说明 |

| --- | --- |

| 键 | 工作流ID 或者 需求类别ID , 根据group_key确定 |

| 值 | 状态英文名 : 状态中文名 |

      ←
      [获取工作流结束状态](/document/api-doc/API文档/api_reference/workflow/get_workflow_last_steps.html) [获取工作流状态中英文名对应关系](/document/api-doc/API文档/api_reference/workflow/get_workflow_status_map.html)
      →
    
