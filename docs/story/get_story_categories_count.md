# 获取需求分类数量

> **来源**: [https://open.tapd.cn/document/api-doc/API文档/api_reference/story/get_story_categories_count.html](https://open.tapd.cn/document/api-doc/API文档/api_reference/story/get_story_categories_count.html)  
> **获取时间**: 2026-03-10 15:19:30

---

# 开放平台文档

- SDK 方法名nodeJspythongolang

- SDK 方法名

- 获取项目下需求分类数量curl 使用 Basic Auth 鉴权调用示例返回结果

- nodeJs

- python

- golang

- curl 使用 Basic Auth 鉴权调用示例

- 返回结果

# #说明

计算符合查询条件的需求分类数量并返回

## #SDK 方法名

nodeJs:

[SDK使用方式(opens new window)](https://open.tapd.cn/document/api-doc/SDK/node-README.html)

[插件中使用SDK](/document/plugin-doc/learning/api-and-security/index.html)

方法名::

```
getStoryCategoriesCount

```

# #url

`https://api.tapd.cn/story_categories/count`

# #支持格式

JSON/XML（默认JSON格式）

# #HTTP请求方式

GET

# #请求数限制

只返回需求分类数量

# #请求参数

| 字段名 | 必选 | 类型及范围 | 说明 | 特殊规则 |

| --- | --- | --- | --- | --- |

| id | 否 | integer | id | 支持多ID查询 |

| workspace_id | 是 | integer | 项目ID |  |

| name | 否 | string | 需求分类名称 | 支持模糊匹配 |

| description | 否 | string | 需求分类描述 |  |

| parent_id | 否 | integer | 父分类ID |  |

| created | 否 | datetime | 创建时间 | 支持时间查询 |

| modified | 否 | datetime | 最后修改时间 | 支持时间查询 |

# #调用示例及返回结果

## #获取项目下需求分类数量

### #curl 使用 Basic Auth 鉴权调用示例

`curl -u 'api_user:api_password' 'https://api.tapd.cn/story_categories/count?workspace_id=10158231'`

### #返回结果

```
{
    "status": 1,
    "data": {
        "count": 5
    },
    "info": "success"
}

```

      ←
      [获取需求分类](/document/api-doc/API文档/api_reference/story/get_story_categories.html) [获取指定分类需求数量](/document/api-doc/API文档/api_reference/story/count_by_categories.html)
      →
    
