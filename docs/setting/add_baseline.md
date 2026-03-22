# 创建基线接口

> **来源**: [https://open.tapd.cn/document/api-doc/API文档/api_reference/setting/add_baseline.html](https://open.tapd.cn/document/api-doc/API文档/api_reference/setting/add_baseline.html)  
> **获取时间**: 2026-03-10 15:22:24

---

# 开放平台文档

- SDK 方法名nodeJspythongolangcurl 使用 Basic Auth 鉴权调用示例

- 返回结果

- 基线重要字段说明

- nodeJs

- python

- golang

- curl 使用 Basic Auth 鉴权调用示例

# #说明

新建基线，返回新建基线的数据

# #url

`https://api.tapd.cn/baselines`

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

| name | 否 | string | 标题 |

| version_id | 否 | integer | 版本 |

| description | 否 | string | 详细描述 |

| owner | 否 | string | 处理人 |

| completed | 否 | string | 状态 |

| due | 否 | date | 预计结束 |

# #调用示例及返回结果

### #curl 使用 Basic Auth 鉴权调用示例

`curl -u 'api_user:api_password' -d 'workspace_id=10104801&name=创建基线' 'https://api.tapd.cn/baselines'`

## #返回结果

```
{
    "status": 1,
    "data": {
        "Baseline": {
            "id": "1010104801101308345",
            "name": "创建基线",
            "description": "",
            "created": "2020-12-08 16:22:36",
            "owner": "",
            "due": null,
            "completed": "0",
            "default": "0",
            "version_id": "0",
            "module_id": "0",
            "svn_tag": "0",
            "svn_project_id": "0",
            "svn_path_id": "0",
            "svn_sync_type": "",
            "workspace_id": "10104801"
        }
    },
    "info": "success"
}

```

# #基线字段说明

## #基线重要字段说明

| 字段 | 说明 |

| --- | --- |

| id | id |

| workspace_id | 项目ID |

| name | 标题 |

| version_id | 版本ID |

| description | 详细描述 |

| completed | 0（未完成）1（完成状态） |

| due | 预计结束 |

| owner | 处理人 |

| created | 创建时间 |

      ←
      [更新模块接口](/document/api-doc/API文档/api_reference/setting/update_module.html) [创建特性接口](/document/api-doc/API文档/api_reference/setting/add_feature.html)
      →
    
