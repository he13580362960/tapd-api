# 获取项目成员列表

> **来源**: [https://open.tapd.cn/document/api-doc/API文档/api_reference/workspace/users.html](https://open.tapd.cn/document/api-doc/API文档/api_reference/workspace/users.html)  
> **获取时间**: 2026-03-10 15:22:00

---

# 说明 | 开放平台文档

# #说明

返回符合查询条件的所有项目成员（无分页）

# #url

`https://api.tapd.cn/workspaces/users`

# #支持格式

JSON/XML（默认JSON格式）

# #HTTP请求方式

GET

# #请求数限制

一次返回所有符合条件的值
一次只能查一个项目

# #请求参数

| 字段名 | 必选 | 类型及范围 | 说明 | 特殊规则 |

| --- | --- | --- | --- | --- |

| workspace_id | 是 | integer | 项目id 或者 公司id | 无 |

| user | 否 | string | 用户昵称 | 支持多昵称过滤，用,分隔 |

| fields | 否 | string | 需要查的字段值 | user,user_id,role_id,name,email,real_join_time 可选，以,分隔 |

# #调用示例及返回结果

## #获取项目成员列表

### #curl 使用 Basic Auth 鉴权调用示例

`curl -u 'api_user:api_password' 'https://api.tapd.cn/workspaces/users?workspace_id=20003271'`

### #返回结果

```
{
    "status": 1,
    "data": [
        {
            "UserWorkspace": {
                "user": "wiki",
                "role_id": [
                    "1000000000000000002"
                ]
            }
        },
        {
            "UserWorkspace": {
                "user": "zgd",
                "role_id": [
                    "1000000000000000089"
                ]
            }
        },
        {
            "UserWorkspace": {
                "user": "laili",
                "role_id": [
                    "1000000000000000089"
                ]
            }
        },
        {
            "UserWorkspace": {
                "user": "Leozhang",
                "role_id": [
                    "1000000000000000089"
                ]
            }
        },
        {
            "UserWorkspace": {
                "user": "evonneliu",
                "role_id": [
                    "1000000000000000089"
                ]
            }
        },
        {
            "UserWorkspace": {
                "user": "rafer",
                "role_id": [
                    "1000000000000000089"
                ]
            }
        },
        {
            "UserWorkspace": {
                "user": "anye",
                "role_id": [
                    "1000000000000000089"
                ]
            }
        },
        {
            "UserWorkspace": {
                "user": "瑞波",
                "role_id": [
                    "1000000000000000089"
                ]
            }
        },
        {
            "UserWorkspace": {
                "user": "fogeen",
                "role_id": [
                    "1000000000000000089"
                ]
            }
        },
        {
            "UserWorkspace": {
                "user": "lijun1",
                "role_id": [
                    "1000000000000000089"
                ]
            }
        },
        {
            "UserWorkspace": {
                "user": "gingkolv",
                "role_id": [
                    "1000000000000000089"
                ]
            }
        },
        {
            "UserWorkspace": {
                "user": "cleverliu",
                "role_id": [
                    "1000000000000000089"
                ]
            }
        },
        {
            "UserWorkspace": {
                "user": "六月月月",
                "role_id": [
                    "1000000000000000089"
                ]
            }
        },
        {
            "UserWorkspace": {
                "user": "二卫",
                "role_id": [
                    "1000000000000000089"
                ]
            }
        }
    ],
    "info": "success"
}

```

# #项目相关接口字段说明

## #项目相关重要字段说明

| 字段 | 说明 |

| --- | --- |

| user | 成员昵称 |

| role_id | 用户组ID |

| email | 成员邮箱号 |

| name | 真实姓名 |

| real_join_time | 加入项目（公司）时间 |

      ←
      [获取用户参与的项目列表](/document/api-doc/API文档/api_reference/workspace/user_participant_projects.html) [获取项目自定义字段](/document/api-doc/API文档/api_reference/workspace/workspace_custom_field_settings.html)
      →
    
