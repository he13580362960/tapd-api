# 添加项目成员

> **来源**: [https://open.tapd.cn/document/api-doc/API文档/api_reference/workspace/add_workspace_member.html](https://open.tapd.cn/document/api-doc/API文档/api_reference/workspace/add_workspace_member.html)  
> **获取时间**: 2026-03-10 15:21:55

---

# 开放平台文档

- SDK 方法名nodeJspythongolang

- 添加 davidning 到项目 10104801，角色为 测试人员 产品人员curl 使用 Basic Auth 鉴权调用示例返回结果

- nodeJs

- python

- golang

- curl 使用 Basic Auth 鉴权调用示例

- 返回结果

# #说明

添加项目成员

# #url

`https://api.tapd.cn/workspaces/add_workspace_member`

# #支持格式

JSON/XML（默认JSON格式）

# #HTTP请求方式

POST

# #请求数限制

一次添加一位成员。如果项目下已存在该成员，则更新（角色组）

# #请求参数

| 字段名 | 必选 | 类型及范围 | 说明 | 特殊规则 |

| --- | --- | --- | --- | --- |

| workspace_id | 是 | integer | 待加入的项目ID |  |

| nick | 是 | string | 用户的英文昵称 |  |

| company_id | 否 | integer | 成员所在公司ID（云端必填） |  |

| role_ids | 否 | string | 角色组 | 多个使用 , 分隔。项目下所有角色取值参考文档：获取用户组ID对照关系接口 |

# #调用示例及返回结果

## #添加 davidning 到项目 10104801，角色为 测试人员 产品人员

### #curl 使用 Basic Auth 鉴权调用示例

`curl -u "api_user:api_password" -d 'workspace_id=10104801&nick=davidning&role_ids=1000000000000000010,1000000000000000015' 'https://api.tapd.cn/workspaces/add_workspace_member'`

### #返回结果

```
{
    "status": 1,
    "data": {
        "success": true
    },
    "info": "add member davidning to 10104801 success"
}

```

      ←
      [获取指定项目成员](/document/api-doc/API文档/api_reference/workspace/get_workspace_users.html) [获取公司项目列表](/document/api-doc/API文档/api_reference/workspace/projects.html)
      →
    
