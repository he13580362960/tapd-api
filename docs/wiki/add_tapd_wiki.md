# 创建 wiki

> **来源**: [https://open.tapd.cn/document/api-doc/API文档/api_reference/wiki/add_tapd_wiki.html](https://open.tapd.cn/document/api-doc/API文档/api_reference/wiki/add_tapd_wiki.html)  
> **获取时间**: 2026-03-10 15:21:30

---

# 说明 | 开放平台文档

# #说明

新建Wiki，返回新建Wiki的数据

## #SDK 方法名

nodeJs:

[SDK使用方式(opens new window)](https://open.tapd.cn/document/api-doc/SDK/node-README.html)

[插件中使用SDK](/document/plugin-doc/learning/api-and-security/index.html)

方法名::

```
addTapdWiki

```

# #url

`https://api.tapd.cn/tapd_wikis`

# #支持格式

JSON/XML（默认JSON格式）

# #HTTP请求方式

POST

# #请求数限制

一次插入一条数据

# #请求参数

| 字段名 | 必选 | 类型及范围 | 说明 |

| --- | --- | --- | --- |

| name | 是 | string | 标题 |

| markdown_description | 否 | string | Markdown |

| description | 否 | string | 富文本 |

| creator | 是 | string | 创建人 |

| note | 否 | string | 备注 |

| workspace_id | 是 | integer | 项目ID |

| parent_wiki_id | 否 | string | 父wiki名 |

# #调用示例及返回结果

## #在项目下创建 wiki

### #curl 使用 Basic Auth 鉴权调用示例

`curl -u 'api_user:api_password' -d 'name=test111&description=xxxxxxx&workspace_id=10104801&creator=v_xuanfang' 'https://api.tapd.cn/tapd_wikis'`

### #返回结果

```
{
    "status": 1,
    "data": {
        "Wiki": {
            "id": "1210104801000043897",
            "name": "test111",
            "workspace_id": "10104801",
            "description": "xxxxxxx",
            "markdown_description": "",
            "is_rich": "1",
            "parent_wiki_id": "0",
            "note": "",
            "view_count": "0",
            "created": "2020-08-26 10:15:28",
            "creator": "v_xuanfang",
            "modified": "2020-08-26 10:15:28",
            "modifier": "v_xuanfang"
        }
    },
    "info": "success"
}

# Wiki字段说明
## Wiki重要字段说明
|字段|说明|
|:----:|:----:|
| id | ID |
| name | 标题 |
| description | 富文本 |
| markdown_description | Markdown |
| parent_wiki_id | 父wiki ID |
| author | 修改人 |
| creator | 创建人 |
| note | 备注 |
| view_count | 浏览量 |
| created | 创建时间 |
| modified | 最后修改时间 |
| modifier | 最后修改人 |
| workspace_id | 项目ID |

```

      ←
      [解除TAPD对象与流水线构建记录的关联关系](/document/api-doc/API文档/api_reference/pipeline/delete_third_relations.html) [获取 wiki](/document/api-doc/API文档/api_reference/wiki/get_tapd_wikis.html)
      →
    
