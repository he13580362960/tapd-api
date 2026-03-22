# 获取wiki附件数量

> **来源**: [https://open.tapd.cn/document/api-doc/API文档/api_reference/wiki/get_tapd_wikis_attachments_count.html](https://open.tapd.cn/document/api-doc/API文档/api_reference/wiki/get_tapd_wikis_attachments_count.html)  
> **获取时间**: 2026-03-10 15:21:38

---

# 开放平台文档

- SDK 方法名nodeJspythongolang

- 获取项目下 wiki附件 的数量curl 使用 Basic Auth 鉴权调用示例返回结果

- nodeJs

- python

- golang

- curl 使用 Basic Auth 鉴权调用示例

- 返回结果

# #说明

计算符合查询条件的Wiki附件数量并返回

# #url

`https://api.tapd.cn/tapd_wikis_attachments/count`

# #支持格式

JSON/XML（默认JSON格式）

# #HTTP请求方式

GET

# #请求数限制

只返回Wiki附件数量

# #请求参数

| 字段名 | 必选 | 类型及范围 | 说明 | 特殊规则 |

| --- | --- | --- | --- | --- |

| id | 否 | integer | id |  |

| filename | 否 | string | 文件名 |  |

| size | 否 | int | 文件大小，字节 |  |

| owner | 否 | string | 上传者 |  |

| workspace_id | 是 | integer | 项目ID |  |

| created | 否 | datetime | 创建时间 | 支持时间查询 |

| modified | 否 | datetime | 最后修改时间 | 支持时间查询 |

| wiki_id | 否 | integer | 关联的wiki id |  |

# #调用示例及返回结果

## #获取项目下 wiki附件 的数量

### #curl 使用 Basic Auth 鉴权调用示例

`curl -u 'api_user:api_password' 'https://api.tapd.cn/tapd_wikis_attachments/count?workspace_id=10104801'`

### #返回结果

```
{
    "status": 1,
    "data": {
        "count": 23
    },
    "info": "success"
}

```

      ←
      [获取wiki标签信息数量](/document/api-doc/API文档/api_reference/wiki/get_tapd_wikis_tags_count.html) [新建看板工作项](/document/api-doc/API文档/api_reference/board/add_board_card.html)
      →
    
