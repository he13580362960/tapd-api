# 创建特性接口

> **来源**: [https://open.tapd.cn/document/api-doc/API文档/api_reference/setting/add_feature.html](https://open.tapd.cn/document/api-doc/API文档/api_reference/setting/add_feature.html)  
> **获取时间**: 2026-03-10 15:22:27

---

# 开放平台文档

- SDK 方法名nodeJspythongolangcurl 使用 Basic Auth 鉴权调用示例

- 返回结果

- 特性字段重要字段说明

- nodeJs

- python

- golang

- curl 使用 Basic Auth 鉴权调用示例

# #说明

新建特性，返回新建特性的数据

# #url

`https://api.tapd.cn/features`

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

# #调用示例及返回结果

### #curl 使用 Basic Auth 鉴权调用示例

`curl -u 'api_user:api_password' -d 'workspace_id=10104801&name=创建1' 'https://api.tapd.cn/features'`

## #返回结果

```
{
    "status": 1,
    "data": [
        {
            "Feature": {
                "id": "1010104801000049305",
                "name": "创建1",
                "description": "jx",
                "created": "2020-11-24 16:58:15",
                "owner": "",
                "due": "1970-01-01",
                "completed": "0",
                "default": "0",
                "module_id": "1010104801007551425",
                "release_id": "0",
                "release_name": "",
                "priority": "0",
                "estimate": "0",
                "estimate_completed": "0",
                "modified": "2020-11-30 17:26:39",
                "workspace_id": "10104801"
            }
        }
    ],
    "info": "success"
}

```

# #特性字段说明

## #特性字段重要字段说明

| 字段 | 说明 |

| --- | --- |

| id | ID |

| name | 标题 |

| description | 详细描述 |

| completed | 完成状态 |

| due | 预计结束时间 |

| created | 创建时间 |

| module_id | 模块id |

| modified | 最后修改时间 |

| workspace_id | 项目id |

      ←
      [创建基线接口](/document/api-doc/API文档/api_reference/setting/add_baseline.html) [复制需求类别接口](/document/api-doc/API文档/api_reference/setting/copy_workitem_type_setting.html)
      →
    
