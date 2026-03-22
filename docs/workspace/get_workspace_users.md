# 获取指定项目成员

> **来源**: [https://open.tapd.cn/document/api-doc/API文档/api_reference/workspace/get_workspace_users.html](https://open.tapd.cn/document/api-doc/API文档/api_reference/workspace/get_workspace_users.html)  
> **获取时间**: 2026-03-10 15:21:56

---

# 开放平台文档

- SDK 方法名nodeJspythongolang

- 获取项目成员列表curl 使用 Basic Auth 鉴权调用示例返回结果

- 获取项目成员邮箱的列表curl 使用 Basic Auth 鉴权调用示例返回结果

- 项目相关重要字段说明

- nodeJs

- python

- golang

- curl 使用 Basic Auth 鉴权调用示例

- 返回结果

- curl 使用 Basic Auth 鉴权调用示例

- 返回结果

# #说明

获取指定项目成员（无分页）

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

| workspace_id | 是 | integer | 项目 id | 无 |

| fields | 否 | string | 需要查的字段值 | user,role_id,email,tof_id 可选，以,分隔 |

# #调用示例及返回结果

## #获取项目成员列表

### #curl 使用 Basic Auth 鉴权调用示例

`curl -u 'api_user:api_password' 'https://api.tapd.cn/workspaces/users?workspace_id=10158231'`

### #返回结果

```
{
    "status": 1,
    "data": [
        {
            "UserWorkspace": {
                "user": "anyechen",
                "role_id": [
                    "1000000000000000002",
                    "1000000000000000009"
                ],
                "name": "陈安业",
                "join_project_time": "2024-09-10",
                "real_join_time": "2024-09-10",
                "status": "1",
                "allocation": "100"
            }
        }
    ],
    "info": "success"
}

```

## #获取项目成员邮箱的列表

### #curl 使用 Basic Auth 鉴权调用示例

`curl -u 'api_user:api_password' 'https://api.tapd.cn/workspaces/users?workspace_id=10158231&fields=user,email'`

### #返回结果

```
{
    "status": 1,
    "data": [
        {
            "UserWorkspace": {
                "email": "",
                "user": "anyechen"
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

| user | 成员昵称 |

| role_id | 成员角色 id |

| email | 成员邮箱 |

| name | 中文名称 |

      ←
      [获取项目信息](/document/api-doc/API文档/api_reference/workspace/get_workspace_info.html) [添加项目成员](/document/api-doc/API文档/api_reference/workspace/add_workspace_member.html)
      →
    
