# 获取发布计划数量接口

> **来源**: [https://open.tapd.cn/document/api-doc/API文档/api_reference/release/get_new_releases_count.html](https://open.tapd.cn/document/api-doc/API文档/api_reference/release/get_new_releases_count.html)  
> **获取时间**: 2026-03-10 15:21:21

---

# 开放平台文档

- SDK 方法名nodeJspythongolang

- SDK 方法名

- 获取项目下发布计划数量curl 调用示例返回结果

- nodeJs

- python

- golang

- curl 调用示例

- 返回结果

# #说明

返回符合查询条件的发布计划数量
[旧版发布计划数量接口](https://open.tapd.cn/document/api-doc/API文档/api_reference/release/get_releases_count.html)

## #SDK 方法名

nodeJs:

[SDK使用方式(opens new window)](https://open.tapd.cn/document/api-doc/SDK/node-README.html)

[插件中使用SDK](/document/plugin-doc/learning/api-and-security/index.html)

方法名::

```
getNewReleasesCount

```

# #url

`https://api.tapd.cn/new_releases/count`

# #支持格式

JSON/XML（默认JSON格式）

# #HTTP请求方式

GET

# #请求参数

| 字段名 | 必选 | 类型及范围 | 说明 | 特殊规则 |

| --- | --- | --- | --- | --- |

| id | 否 | integer | id | 支持多ID查询 |

| workspace_id | 是 | integer | 项目ID |  |

| name | 否 | string | 标题 | 支持模糊匹配 |

| description | 否 | string | 详细描述 |  |

| startdate | 否 | date | 开始时间 |  |

| enddate | 否 | date | 结束时间 |  |

| creator | 否 | string | 结束时间 |  |

| created | 否 | datetime | 创建时间 | 支持时间查询 |

| modified | 否 | timestamp | 最后修改时间 | 支持时间查询 |

| status | 否 | enum('done','open') | 状态 |  |

# #调用示例及返回结果

## #获取项目下发布计划数量

### #curl 调用示例

`curl -u 'api_user:api_password' 'https://api.tapd.cn/new_releases/count?workspace_id=10158231'`

### #返回结果

```
{
    "status": 1,
    "data": {
        "count": 1
    },
    "info": "success"
}

```

      ←
      [获取发布计划接口](/document/api-doc/API文档/api_reference/release/get_new_releases.html) [获取发布评审](/document/api-doc/API文档/api_reference/release/get_launch_forms.html)
      →
    
