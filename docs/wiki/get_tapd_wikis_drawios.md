# 获取wiki drawio数据

> **来源**: [https://open.tapd.cn/document/api-doc/API文档/api_reference/wiki/get_tapd_wikis_drawios.html](https://open.tapd.cn/document/api-doc/API文档/api_reference/wiki/get_tapd_wikis_drawios.html)  
> **获取时间**: 2026-03-10 15:21:33

---

# 开放平台文档

- SDK 方法名nodeJspythongolang

- 获取wiki drawio数据curl 使用 Basic Auth 鉴权调用示例返回结果

- nodeJs

- python

- golang

- curl 使用 Basic Auth 鉴权调用示例

- 返回结果

# #说明

返回符合查询条件的Wiki drawio数据

# #url

`https://api.tapd.cn/tapd_wikis_drawios`

# #支持格式

JSON/XML（默认JSON格式）

# #HTTP请求方式

GET

# #请求数限制

返回1条记录

# #请求参数

| 字段名 | 必选 | 类型及范围 | 说明 | 特殊规则 |

| --- | --- | --- | --- | --- |

| id | 是 | integer | id | drawio数据的id，在wiki内容里 |

| workspace_id | 是 | integer | 项目ID |  |

| token | 否 | string | 验证用token | 如果wiki内容里有token，必须传，如果没有，则不用 |

# #调用示例及返回结果

## #获取wiki drawio数据

### #curl 使用 Basic Auth 鉴权调用示例

`curl -u 'api_user:api_password' 'https://api.tapd.cn/tapd_wikis_drawios?workspace_id=10104801&id=1100000000000001102'`

### #返回结果

```
{
  "status": 1,
  "data": {
    "StaticData": {
      "id": "1100000000000001102",
      "values": "<mxGraphModel dx=\"1090\" dy=\"638\" grid=\"1\" gridSize=\"10\" guides=\"1\" tooltips=\"1\" connect=\"1\" arrows=\"1\" fold=\"1\" page=\"1\" pageScale=\"1\" pageWidth=\"827\" pageHeight=\"1169\"><root><mxCell id=\"0\"/><mxCell id=\"1\" parent=\"0\"/><mxCell id=\"2\" value=\"Text\" style=\"text;html=1;resizable=0;points=[];autosize=1;align=left;verticalAlign=top;spacingTop=-4;\" vertex=\"1\" parent=\"1\"><mxGeometry x=\"376\" y=\"238\" width=\"40\" height=\"20\" as=\"geometry\"/></mxCell></root></mxGraphModel>"
    }
  },
  "info": "success"
}

```

# #字段说明

- values：drawio的xml数据

      ←
      [更新 wiki](/document/api-doc/API文档/api_reference/wiki/update_tapd_wiki.html) [获取wiki关注人数据](/document/api-doc/API文档/api_reference/wiki/get_tapd_wikis_followers.html)
      →
    
