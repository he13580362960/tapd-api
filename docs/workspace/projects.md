# 获取公司项目列表

> **来源**: [https://open.tapd.cn/document/api-doc/API文档/api_reference/workspace/projects.html](https://open.tapd.cn/document/api-doc/API文档/api_reference/workspace/projects.html)  
> **获取时间**: 2026-03-10 15:21:58

---

# 说明 | 开放平台文档

# #说明

返回符合查询条件的所有项目（无分页）

# #url

`https://api.tapd.cn/workspaces/projects`

# #支持格式

JSON/XML（默认JSON格式）

# #HTTP请求方式

GET

# #请求数限制

一次返回所有符合条件的值,只能传公司参数，一次只能查一个公司

# #请求参数

| 字段名 | 必选 | 类型及范围 | 说明 | 特殊规则 |

| --- | --- | --- | --- | --- |

| company_id | 是 | integer | 公司ID | 无 |

| category | 否 | string | 项目类型, project:项目协作, mini_project:轻协作 | 无 |

| with_extends | 否 | integer | 值=1可以返回自定义字段 | 无 |

# #调用示例及返回结果

## #获取公司项目列表

### #curl 调用示例

`curl -u 'api_user:api_password' 'https://api.tapd.cn/workspaces/projects?company_id=20003261&category=project'`

### #返回结果

```
{
    "status": 1,
    "data": [
        {
            "Workspace": {
                "id": "20026861",
                "name": "产品运营2015",
                "pretty_name": "20026861",
                "description": null,
                "status": "normal",
                "parent_id": "10104550",
                "category": "project",
                "secrecy": "0",
                "created": "2016-03-10 17:01:45",
                "creator_id": "0",
                "creator": "张贺",
                "begin_date": "2019-08-14",
                "end_date": "2019-07-15",
                "member_count": 271
            }
        },
        {
            "Workspace": {
                "id": "20033151",
                "name": "用户支持体系",
                "pretty_name": "20033151",
                "description": "",
                "status": "normal",
                "parent_id": "20026861",
                "category": "project",
                "secrecy": "0",
                "created": "2016-04-18 10:56:45",
                "creator_id": "0",
                "creator": "果子不吃果子",
                "begin_date": null,
                "end_date": null,
                "member_count": 22
            }
        }
    ],
    "info": "success"
}

```

# #项目字段说明

## #项目重要字段说明

| 字段 | 说明 |

| --- | --- |

| id | 项目 id |

| name | 项目名称 |

| status | 项目状态 |

| category | 项目类型 |

| parent_id | 父项目ID |

| begin_date | 项目开始时间 |

| end_date | 项目结束时间 |

| created | 项目创建时间 |

| creator_id | 项目创建者 id |

| creator | 项目创建者的名字和邮箱 |

| member_count | 项目人数 |

| WorkspaceExtends | 下列数据为自定义字段 |

      ←
      [添加项目成员](/document/api-doc/API文档/api_reference/workspace/add_workspace_member.html) [获取用户组ID对照关系](/document/api-doc/API文档/api_reference/workspace/roles.html)
      →
    
