# 创建发布计划接口

> **来源**: [https://open.tapd.cn/document/api-doc/API文档/api_reference/release/add_new_release.html](https://open.tapd.cn/document/api-doc/API文档/api_reference/release/add_new_release.html)  
> **获取时间**: 2026-03-10 15:21:18

---

# 说明 | 开放平台文档

# #说明

创建发布计划，返回创建发布计划的数据
[旧版发布计划创建接口](https://open.tapd.cn/document/api-doc/API文档/api_reference/release/add_release.html)

## #SDK 方法名

nodeJs:

[SDK使用方式(opens new window)](https://open.tapd.cn/document/api-doc/SDK/node-README.html)

[插件中使用SDK](/document/plugin-doc/learning/api-and-security/index.html)

方法名::

```
addNewRelease

```

# #url

`https://api.tapd.cn/new_releases`

# #支持格式

JSON/XML（默认JSON格式）

# #HTTP请求方式

POST

# #请求数限制

一次插入一条数据

# #请求参数

| 字段名 | 必选 | 类型及范围 | 说明 |

| --- | --- | --- | --- |

| workspace_id | 是 | integer | 项目ID |

| name | 是 | string | 标题 |

| description | 否 | string | 详细描述 |

| startdate | 是 | date | 开始时间 |

| enddate | 是 | date | 结束时间 |

| creator | 否 | string | 创建人 |

# #调用示例及返回结果

### #curl 使用 Basic Auth 鉴权调用示例

`curl -u 'api_user:api_password' -d 'workspace_id=10104801&name=test2&startdate=2020-10-20&enddate=2020-11-20' 'https://api.tapd.cn/new_releases'`

## #返回结果

```
{
    "status": 1,
    "data": {
        "Release": {
            "id": "1010104801100003081",
            "workspace_id": "10104801",
            "name": "test2",
            "description": null,
            "startdate": "2020-10-20",
            "enddate": "2020-11-20",
            "creator": "dev",
            "created": "2020-10-27 11:09:14",
            "modified": "2020-10-27 11:09:14",
            "status": "open"
        }
    },
    "info": "success"
}

```

# #版本字段说明

## #版本字段重要字段说明

| 字段 | 说明 |

| --- | --- |

| id | ID |

| workspace_id | 项目ID |

| name | 标题 |

| description | 详细描述 |

| creator | 创建人 |

| startdate | 开始时间 |

| enddate | 结束时间 |

| created | 创建时间 |

| modified | 最后修改时间 |

| modified | 状态 |

      ←
      [获取测试设计标签数据](/document/api-doc/API文档/api_reference/testx/design/list_label.html) [获取发布评审依据](/document/api-doc/API文档/api_reference/release/get_launch_accessories.html)
      →
    
