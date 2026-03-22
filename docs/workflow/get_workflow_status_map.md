# 获取工作流状态中英文名对应关系

> **来源**: [https://open.tapd.cn/document/api-doc/API文档/api_reference/workflow/get_workflow_status_map.html](https://open.tapd.cn/document/api-doc/API文档/api_reference/workflow/get_workflow_status_map.html)  
> **获取时间**: 2026-03-10 15:22:10

---

# 开放平台文档

- SDK 方法名nodeJspythongolang

- 获取项目缺陷工作流状态中英文名对应关系curl 使用 Basic Auth 鉴权调用示例返回结果

- 获取项目需求工作流状态中英文名对应关系curl 使用 Basic Auth 鉴权调用示例返回结果

- nodeJs

- python

- golang

- curl 使用 Basic Auth 鉴权调用示例

- 返回结果

- curl 使用 Basic Auth 鉴权调用示例

- 返回结果

# #说明

获取工作流状态中英文名对应关系

# #url

`https://api.tapd.cn/workflows/status_map`

# #支持格式

JSON/XML（默认JSON格式）

# #HTTP请求方式

GET

# #请求数限制

一次只能获取一个项目的工作流状态中英文名对应关系

# #请求参数

| 字段名 | 必选 | 类型及范围 | 说明 | 特殊规则 |

| --- | --- | --- | --- | --- |

| workspace_id | 是 | integer | 项目ID |  |

| system | 是 | string | 系统名。取 bug （缺陷的）或者 story（需求的） |  |

| workitem_type_id | 否 | integer | 需求类别id(获取需求类别ID接口：获取需求类别查询需求状态时需必传 |  |

# #调用示例及返回结果

## #获取项目缺陷工作流状态中英文名对应关系

### #curl 使用 Basic Auth 鉴权调用示例

`curl -u 'api_user:api_password' 'https://api.tapd.cn/workflows/status_map?system=bug&workspace_id=10158231'`

### #返回结果

```
{
    "status": 1,
    "data": {
        "closed": "已关闭",
        "new": "新",
        "reopened": "重新打开",
        "in_progress": "接受\/处理",
        "resolved": "已解决",
        "rejected": "已拒绝",
        "verified": "已验证"
    },
    "info": "success"
}

```

## #获取项目需求工作流状态中英文名对应关系

### #curl 使用 Basic Auth 鉴权调用示例

`curl -u 'api_user:api_password' 'https://api.tapd.cn/workflows/status_map?system=story&workspace_id=10158231'`

### #返回结果

```
{
    "status": 1,
    "data": {
        "planning": "规划中",
        "developing": "实现中",
        "resolved": "已实现",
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
      [获取所有结束状态](/document/api-doc/API文档/api_reference/workflow/get_workflow_all_last_steps.html) [获取工作流起始状态](/document/api-doc/API文档/api_reference/workflow/get_workflow_first_step.html)
      →
    
