# 获取wiki标签信息数量

> **来源**: [https://open.tapd.cn/document/api-doc/API文档/api_reference/wiki/get_tapd_wikis_tags_count.html](https://open.tapd.cn/document/api-doc/API文档/api_reference/wiki/get_tapd_wikis_tags_count.html)  
> **获取时间**: 2026-03-10 15:21:37

---

# 开放平台文档

- SDK 方法名nodeJspythongolang

- 获取项目下的wiki标签信息数量curl 使用 Basic Auth 鉴权调用示例返回结果

- nodeJs

- python

- golang

- curl 使用 Basic Auth 鉴权调用示例

- 返回结果

# #说明

返回符合查询条件的所有Wiki的标签信息（wiki与标签的映射关系）数量

# #url

`https://api.tapd.cn/tapd_wikis_tags/count`

# #支持格式

JSON/XML（默认JSON格式）

# #HTTP请求方式

GET

# #请求参数

| 字段名 | 必选 | 类型及范围 | 说明 | 特殊规则 |

| --- | --- | --- | --- | --- |

| workspace_id | 是 | integer | 项目ID |  |

| wiki_id | 否 | integer | wiki id | 不传取项目下的所有wiki |

| tag | 否 | string | 标签 |  |

| creator | 否 | string | 标签创建人nick |  |

| created | 否 | datetime | 标签创建时间 | 支持时间查询 |

# #调用示例及返回结果

## #获取项目下的wiki标签信息数量

### #curl 使用 Basic Auth 鉴权调用示例

`curl -u 'api_user:api_password' 'https://api.tapd.cn/tapd_wikis_tags/count?workspace_id=10104801'`

### #返回结果

```
{
	"status": 1,
	"data": {
		"count": 2
	},
	"info": "success"
}

```

      ←
      [获取wiki标签信息](/document/api-doc/API文档/api_reference/wiki/get_tapd_wikis_tags.html) [获取wiki附件数量](/document/api-doc/API文档/api_reference/wiki/get_tapd_wikis_attachments_count.html)
      →
    
