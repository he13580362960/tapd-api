# 获取用户参与的项目列表

> **来源**: [https://open.tapd.cn/document/api-doc/API文档/api_reference/workspace/user_participant_projects.html](https://open.tapd.cn/document/api-doc/API文档/api_reference/workspace/user_participant_projects.html)  
> **获取时间**: 2026-03-10 15:21:59

---

# 说明 | 开放平台文档

# #说明

获取用户参与的项目列表（无分页）

# #url

`https://api.tapd.cn/workspaces/user_participant_projects`

# #支持格式

JSON/XML（默认JSON格式）

# #HTTP请求方式

GET

# #请求数限制

一次返回所有符合条件的值,只能传用户 nick 参数，一次只能查一个用户

# #请求参数

| 字段名 | 必选 | 类型及范围 | 说明 | 特殊规则 |

| --- | --- | --- | --- | --- |

| nick | 是 | string | 成员昵称 | 无 |

| company_id | 是 | int | 公司ID | 无 |

# #调用示例及返回结果

## #获取 anyechen 参与的项目列表

### #curl 使用 Basic Auth 鉴权调用示例

`curl -u 'api_user:api_password' 'https://api.tapd.cn/workspaces/user_participant_projects?nick=anyechen'`

### #返回结果

```
{
    "status": 1,
    "data": [
        {
            "Workspace": {
                "id": "755",
                "name": "TAPD平台",
                "pretty_name": "tapd",
                "category": "product",
                "status": "normal",
                "description": "研发管理平台",
                "begin_date": "2006-04-13",
                "end_date": "2017-09-27",
                "external_on": "1",
                "creator": "",
                "created": "2007-05-01 00:00:00"
            }
        }
    ],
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

| status | 项目状态 |

| description | 项目描述 |

| begin_date | 开始时间 |

| end_date | 结束时间 |

| external_on | 是否开通外网 |

| creator | 项目创建者的名字 |

| created | 项目创建时间 |

      ←
      [获取用户组ID对照关系](/document/api-doc/API文档/api_reference/workspace/roles.html) [获取项目成员列表](/document/api-doc/API文档/api_reference/workspace/users.html)
      →
    
