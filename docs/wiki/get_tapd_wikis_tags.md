# 获取wiki标签信息

> **来源**: [https://open.tapd.cn/document/api-doc/API文档/api_reference/wiki/get_tapd_wikis_tags.html](https://open.tapd.cn/document/api-doc/API文档/api_reference/wiki/get_tapd_wikis_tags.html)  
> **获取时间**: 2026-03-10 15:21:37

---

# 开放平台文档

- SDK 方法名nodeJspythongolang

- 获取项目下 wiki 的标签信息curl 使用 Basic Auth 鉴权调用示例返回结果

- nodeJs

- python

- golang

- curl 使用 Basic Auth 鉴权调用示例

- 返回结果

# #说明

返回符合查询条件的所有Wiki的标签信息（wiki与标签多对多对应）（分页显示，默认一页30条）

# #url

`https://api.tapd.cn/tapd_wikis_tags`

# #支持格式

JSON/XML（默认JSON格式）

# #HTTP请求方式

GET

# #请求数限制

按wiki分页，默认返回 30 条。可通过传 limit 参数设置，最大取 200。也可以传 page 参数翻页

# #请求参数

| 字段名 | 必选 | 类型及范围 | 说明 | 特殊规则 |

| --- | --- | --- | --- | --- |

| workspace_id | 是 | integer | 项目ID |  |

| wiki_id | 否 | integer | wiki id | 不传取项目下的所有wiki |

| tag | 否 | string | 标签 |  |

| creator | 否 | string | 标签创建人nick |  |

| created | 否 | datetime | 标签创建时间 | 支持时间查询 |

| limit | 否 | integer | 设置返回数量限制，默认为30 |  |

| page | 否 | integer | 返回当前数量限制下第N页的数据，默认为1（第一页） |  |

| order | 否 | string | 排序规则，规则：字段名 ASC或者DESC，然后 urlencode | 如按创建时间逆序：order=created%20desc |

# #调用示例及返回结果

## #获取项目下 wiki 的标签信息

### #curl 使用 Basic Auth 鉴权调用示例

`curl -u 'api_user:api_password' 'https://api.tapd.cn/tapd_wikis_tags?workspace_id=10104801'`

### #返回结果

```
{
	"status": 1,
	"data": [
		{
			"Tags": {
				"creator": "huanjinxie",
				"created": "2021-01-07 20:40:05",
				"wiki_id": "1220358527000044697",
				"tag": "首页"
			}
		},
		{
			"Tags": {
				"creator": "huanjinxie",
				"created": "2021-01-07 20:40:05",
				"wiki_id": "1220358527000044697",
				"tag": "测试"
			}
		}
	],
	"info": "success"
}

```

      ←
      [获取wiki可访问范围人员及用户组](/document/api-doc/API文档/api_reference/wiki/get_tapd_wikis_entity_permissions.html) [获取wiki标签信息数量](/document/api-doc/API文档/api_reference/wiki/get_tapd_wikis_tags_count.html)
      →
    
