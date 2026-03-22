# 获取用户组ID对照关系

> **来源**: [https://open.tapd.cn/document/api-doc/API文档/api_reference/workspace/roles.html](https://open.tapd.cn/document/api-doc/API文档/api_reference/workspace/roles.html)  
> **获取时间**: 2026-03-10 15:21:57

---

# 说明 | 开放平台文档

# #说明

获取用户组ID对照关系（无分页）

# #url

`https://api.tapd.cn/roles`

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

# #调用示例及返回结果

## #获取项目用户组ID对照关系

### #curl 使用 Basic Auth 鉴权调用示例

`curl -u 'api_user:api_password' 'https://api.tapd.cn/roles?workspace_id=10104801'`

### #返回结果

```
{
    "status": 1,
    "data": {
        "1000000000000000002": "管理员",
        "1000000000000000009": "开发人员",
        "1000000000000000010": "测试人员",
        "1000000000000000015": "产品人员",
        "1000000000000000014": "项目经理  ",
        "1000000000000000011": "质量管理者",
        "1000000000000000013": "UI人员",
        "1000000000000000006": "关注人",
        "1000000000000000016": "高层管理者",
        "1000000000000000088": "运维人员",
        "1000000000000000018": "访客",
        "1000000000000000017": "其他"
    },
    "info": "success"
}

```

      ←
      [获取公司项目列表](/document/api-doc/API文档/api_reference/workspace/projects.html) [获取用户参与的项目列表](/document/api-doc/API文档/api_reference/workspace/user_participant_projects.html)
      →
    
