# 获取基线接口

> **来源**: [https://open.tapd.cn/document/api-doc/API文档/api_reference/setting/get_baselines.html](https://open.tapd.cn/document/api-doc/API文档/api_reference/setting/get_baselines.html)  
> **获取时间**: 2026-03-10 15:22:25

---

# 开放平台文档

- SDK 方法名nodeJspythongolang

- 获取项目下模块的数量curl 使用 Basic Auth 鉴权调用示例返回结果

- 基线重要字段说明

- nodeJs

- python

- golang

- curl 使用 Basic Auth 鉴权调用示例

- 返回结果

# #说明

计算符合查询条件的基线并返回

# #url

`https://api.tapd.cn/baselines`

# #支持格式

JSON/XML（默认JSON格式）

# #HTTP请求方式

GET

# #请求数限制

默认返回 30 条。可通过传 limit 参数设置，最大取 200。也可以传 page 参数翻页

# #请求参数

| 字段名 | 必选 | 类型及范围 | 说明 | 特殊规则 |

| --- | --- | --- | --- | --- |

| id | 否 | integer | id | 支持多ID查询 |

| workspace_id | 是 | integer | 项目ID |  |

| name | 否 | string | 标题 | 支持模糊匹配 |

| version_id | 否 | integer | 版本 |  |

| description | 否 | string | 详细描述 |  |

| owner | 否 | string | 处理人 |  |

| completed | 否 | string | 状态 |  |

| due | 否 | date | 预计结束 |  |

| created | 否 | datetime | 创建时间 | 支持时间查询 |

| limit | 否 | integer | 设置返回数量限制，默认为30 |  |

| page | 否 | integer | 返回当前数量限制下第N页的数据，默认为1（第一页） |  |

| order | 否 | string | 排序规则，规则：字段名 ASC或者DESC，然后 urlencode | 如按创建时间逆序：order=created%20desc |

| fields | 否 | string | 设置获取的字段，多个字段间以','逗号隔开 |  |

# #调用示例及返回结果

## #获取项目下模块的数量

### #curl 使用 Basic Auth 鉴权调用示例

`curl -u 'api_user:api_password' 'https://api.tapd.cn/baselines?workspace_id=10104801'`

`curl 'https://api.tapd.cn/baselines?workspace_id=10104801&access_token=ACCESS_TOKEN'`

### #返回结果

```
{
    "status": 1,
    "data": [
        {
            "Baseline": {
                "id": "1010104801101308343",
                "name": "创建1",
                "description": "更新基线1",
                "created": "2020-11-30 17:09:52",
                "owner": "",
                "due": null,
                "completed": "0",
                "default": "0",
                "version_id": "1010104801001473663",
                "module_id": "0",
                "svn_tag": "0",
                "svn_project_id": "0",
                "svn_path_id": "0",
                "svn_sync_type": "",
                "workspace_id": "10104801"
            }
        },
        {
            "Baseline": {
                "id": "1010104801101007975",
                "name": "b1",
                "description": "",
                "created": "2017-09-11 22:47:02",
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
        }
    ],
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
      [获取特性数量接口](/document/api-doc/API文档/api_reference/setting/get_features_count.html) [获取基线数量接口](/document/api-doc/API文档/api_reference/setting/get_baselines_count.html)
      →
    
