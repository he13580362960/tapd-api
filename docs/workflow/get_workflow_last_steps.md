# 获取工作流结束状态

> **来源**: [https://open.tapd.cn/document/api-doc/API文档/api_reference/workflow/get_workflow_last_steps.html](https://open.tapd.cn/document/api-doc/API文档/api_reference/workflow/get_workflow_last_steps.html)  
> **获取时间**: 2026-03-10 15:22:10

---

# 开放平台文档

- SDK 方法名nodeJspythongolang

- 获取项目缺陷工作流结束状态中英文名对应关系curl 使用 Basic Auth 鉴权调用示例返回结果

- 获取项目需求工作流结束状态中英文名对应关系curl 使用 Basic Auth 鉴权调用示例返回结果

- nodeJs

- python

- golang

- curl 使用 Basic Auth 鉴权调用示例

- 返回结果

- curl 使用 Basic Auth 鉴权调用示例

- 返回结果

# #说明

获取工作流结束状态

# #url

`https://api.tapd.cn/workflows/last_steps`

# #支持格式

JSON/XML（默认JSON格式）

# #HTTP请求方式

GET

# #请求数限制

一次只能获取一个项目的工作流结束状态

# #请求参数

| 字段名 | 必选 | 类型及范围 | 说明 | 特殊规则 |

| --- | --- | --- | --- | --- |

| workspace_id | 是 | integer | 项目ID |  |

| system | 是 | string | 系统名。取 bug （缺陷的）或者 story（需求的） |  |

| workitem_type_id | 否 | integer | 需求类别id（不传则取项目下所有工作流的结束状态） |  |

| type | 否 | string | 节点类型，仅并行工作流需区分。status 状态，step 并行工作流节点。默认只返回结束状态。若需要同时返回结束状态和结束节点，支持数组type[]=status&type[]=step |  |

# #调用示例及返回结果

## #获取项目缺陷工作流结束状态中英文名对应关系

### #curl 使用 Basic Auth 鉴权调用示例

`curl -u 'api_user:api_password' 'https://api.tapd.cn/workflows/last_steps?system=bug&workspace_id=10104801'`

`curl 'https://api.tapd.cn/workflows/last_steps?system=bug&workspace_id=10104801&access_token=ACCESS_TOKEN'`

### #返回结果

```
{
    "status": 1,
    "data": {
        "closed": "已关闭"
    },
    "info": "success"
}

```

## #获取项目需求工作流结束状态中英文名对应关系

### #curl 使用 Basic Auth 鉴权调用示例

`curl -u 'api_user:api_password' 'https://api.tapd.cn/workflows/status_map?system=story&workspace_id=10104801'`

### #返回结果

```
{
    "status": 1,
    "data": {
        "resolved": "已实现x",
        "rejected": "已拒绝"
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
      [获取工作流流转细则](/document/api-doc/API文档/api_reference/workflow/get_workflow_all_transitions.html) [获取所有结束状态](/document/api-doc/API文档/api_reference/workflow/get_workflow_all_last_steps.html)
      →
    
