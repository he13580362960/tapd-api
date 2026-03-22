# 获取项目信息

> **来源**: [https://open.tapd.cn/document/api-doc/API文档/api_reference/workspace/get_workspace_info.html](https://open.tapd.cn/document/api-doc/API文档/api_reference/workspace/get_workspace_info.html)  
> **获取时间**: 2026-03-10 15:21:54

---

# 开放平台文档

- SDK 方法名nodeJspythongolang

- 获取项目10104801的信息curl 使用 Basic Auth 鉴权调用示例返回结果

- 项目相关重要字段说明

- nodeJs

- python

- golang

- curl 使用 Basic Auth 鉴权调用示例

- 返回结果

# #说明

根据项目ID（workspace_id）获取项目信息，包含项目ID,项目名称,状态,创建时间,创建人等信息.

# #url

`https://api.tapd.cn/workspaces/get_workspace_info`

# #支持格式

JSON/XML（默认JSON格式）

# #HTTP请求方式

GET

# #请求参数

| 字段名 | 必选 | 类型及范围 | 说明 | 特殊规则 |

| --- | --- | --- | --- | --- |

| workspace_id | 是 | integer | 项目ID | 无 |

# #调用示例及返回结果

## #获取项目10104801的信息

### #curl 使用 Basic Auth 鉴权调用示例

`curl -u 'api_user:api_password' 'https://api.tapd.cn/workspaces/get_workspace_info?workspace_id=10104801'`

### #返回结果

```
{
    "status": 1,
    "data": {
        "Workspace": {
            "id": "10104801",
            "name": "TAPD 乌云",
            "pretty_name": "tapd_security",
            "category": "product",
            "status": "normal",
            "description": "",
            "begin_date": null,
            "end_date": null,
            "external_on": "0",
            "creator": "",
            "created": "2015-03-27 16:02:02",
            "company_id":123333
        }
    },
    "info": "success"
}

```

# #项目相关字段说明

## #项目相关重要字段说明

| 字段 | 说明 |

| --- | --- |

| id | 项目 id |

| name | 项目名称 |

| pretty_name | 项目英文昵称 |

| category | 项目类别 |

| status | 项目状态: normal 正常，closed 关闭，suspend 挂起 |

| description | 项目描述 |

| begin_date | 开始时间 |

| end_date | 结束时间 |

| closed | 关闭时间 |

| external_on | 是否开通外网 |

| creator | 项目创建者的名字 |

| created | 项目创建时间 |

| product_type | 产品类型 |

| platform_type | 平台类型 |

| is_self_development | 是否自研（1 自研，0 合作） |

| objective | 项目目标 |

| secrecy | 是否保密（1 保密，0 非保密） |

| schedule | 项目进度 |

| milestone | 里程碑 |

| risk | 项目总体风险 |

| company_id | 所属公司ID｜ |

      ←
      [获取子项目信息](/document/api-doc/API文档/api_reference/workspace/get_sub_workspaces.html) [获取指定项目成员](/document/api-doc/API文档/api_reference/workspace/get_workspace_users.html)
      →
    
