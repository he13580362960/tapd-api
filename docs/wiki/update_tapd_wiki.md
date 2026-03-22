# 更新 wiki

> **来源**: [https://open.tapd.cn/document/api-doc/API文档/api_reference/wiki/update_tapd_wiki.html](https://open.tapd.cn/document/api-doc/API文档/api_reference/wiki/update_tapd_wiki.html)  
> **获取时间**: 2026-03-10 15:21:33

---

# 说明 | 开放平台文档

# #说明

更新Wiki，返回Wiki更新后的数据

## #SDK 方法名

nodeJs:

[SDK使用方式(opens new window)](https://open.tapd.cn/document/api-doc/SDK/node-README.html)

[插件中使用SDK](/document/plugin-doc/learning/api-and-security/index.html)

方法名::

```
updateTapdWiki

```

# #url

`https://api.tapd.cn/tapd_wikis`

# #支持格式

JSON/XML（默认JSON格式）

# #HTTP请求方式

POST

# #请求数限制

每次只允许更新一条数据

# #请求参数

| 字段名 | 必选 | 类型及范围 | 说明 |

| --- | --- | --- | --- |

| name | 否 | string | 标题 |

| id | 是 | integer | ID |

| markdown_description | 否 | string | Markdown |

| description | 否 | string | 富文本 |

| note | 否 | string | 备注 |

| workspace_id | 是 | integer | 项目ID |

| parent_wiki_id | 否 | string | 父wiki ID |

# #调用示例及返回结果

## #更新标题为 test111 的内容

### #curl 使用 Basic Auth 鉴权调用示例

`curl -u 'api_user:api_password' -d 'name=test111&description=内容被更新&workspace_id=10104801&id=1210104801000043897' 'https://api.tapd.cn/tapd_wikis'`

### #返回结果

```
{
    "status": 1,
    "data": {
        "Wiki": {
            "id": "1210104801000043897",
            "name": "test111",
            "workspace_id": "10104801",
            "description": "内容被更新",
            "markdown_description": "",
            "is_rich": "1",
            "parent_wiki_id": "0",
            "note": "",
            "view_count": "1",
            "created": "2020-08-26 10:15:28",
            "creator": "v_xuanfang",
            "modified": "2020-08-26 10:30:11",
            "modifier": "dev"
        }
    },
    "info": "success"
}

```

# #Wiki字段说明

## #Wiki重要字段说明

| 字段 | 说明 |

| --- | --- |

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

      ←
      [获取 Wiki 数量](/document/api-doc/API文档/api_reference/wiki/get_tapd_wikis_count.html) [获取wiki drawio数据](/document/api-doc/API文档/api_reference/wiki/get_tapd_wikis_drawios.html)
      →
    
