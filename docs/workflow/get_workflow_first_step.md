# 获取工作流起始状态

> **来源**: [https://open.tapd.cn/document/api-doc/API文档/api_reference/workflow/get_workflow_first_step.html](https://open.tapd.cn/document/api-doc/API文档/api_reference/workflow/get_workflow_first_step.html)  
> **获取时间**: 2026-03-10 15:22:12

---

# 开放平台文档

- SDK 方法名nodeJspythongolangcurl 使用 Basic Auth 鉴权调用示例返回结果

- nodeJs

- python

- golang

- curl 使用 Basic Auth 鉴权调用示例

- 返回结果

# #说明

获取工作流起始状态

# #url

`https://api.tapd.cn/workflows/first_step`

# #支持格式

JSON/XML（默认JSON格式）

# #HTTP请求方式

GET

# #请求数限制

一次只能获取一个项目的工作流起始状态

# #请求参数

| 字段名 | 必选 | 类型及范围 | 说明 | 特殊规则 |

| --- | --- | --- | --- | --- |

| workspace_id | 是 | integer | 项目ID |  |

| system | 是 | string | 系统名。取 bug （缺陷的）或者 story（需求的） |  |

| workitem_type_id | 否 | integer | 需求类别 |  |

| type | 否 | string | 节点类型。默认为 status，返回起始状态。step 返回结束节点，仅并行工作流支持 |  |

# #调用示例及返回结果

### #curl 使用 Basic Auth 鉴权调用示例

`curl -u 'api_user:api_password' 'https://api.tapd.cn/workflows/first_step?system=story&workspace_id=10104801&workitem_type_id=1010104801000022091'`

`curl 'https://api.tapd.cn/workflows/first_step?system=story&workspace_id=10104801&workitem_type_id=1010104801000022091&access_token=ACCESS_TOKEN'`

### #返回结果

```
{
    "status": 1,
    "data": {
        "planning": "规划中"
    },
    "info": "success"
}

```

# #返回字段说明

| 字段 | 说明 |

| --- | --- |

| 键 | 状态英文名 |

| :----: | :----: |

| 值 | 状态中文名 |

| :----: | :----: |

      ←
      [获取工作流状态中英文名对应关系](/document/api-doc/API文档/api_reference/workflow/get_workflow_status_map.html) [获取项目下的工作流列表](/document/api-doc/API文档/api_reference/workflow/get_workflows.html)
      →
    
