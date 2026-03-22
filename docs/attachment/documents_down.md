# 获取单个文档下载链接

> **来源**: [https://open.tapd.cn/document/api-doc/API文档/api_reference/attachment/documents_down.html](https://open.tapd.cn/document/api-doc/API文档/api_reference/attachment/documents_down.html)  
> **获取时间**: 2026-03-10 15:21:48

---

# 开放平台文档

- SDK 方法名nodeJspythongolang

- 项目文档重要字段说明

- nodeJs

- python

- golang

# #说明

获取单个文档下载链接

# #url

`https://api.tapd.cn/documents/down`

# #支持格式

JSON/XML（默认JSON格式）

# #HTTP请求方式

GET

# #请求数限制

每次只能获取一个文档下载链接

# #请求参数

| 字段名 | 必选 | 类型及范围 | 说明 | 特殊规则 |

| --- | --- | --- | --- | --- |

| workspace_id | 是 | integer | 项目ID |  |

| id | 是 | integer | 文档ID |  |

# #调用示例

`curl -u 'api_user:api_password' 'https://api.tapd.cn/documents/down?workspace_id=10104801&id=1010104801001648871'`

# #返回结果

```
{
    "status": 1,
    "data": {
        "Document": {
            "id": "1010104801001648871",
            "workspace_id": "10104801",
            "name": "报告标题.docx",
            "type": "",
            "folder_id": "1010104801000035293",
            "creator": "anyechen",
            "modifier": "anyechen",
            "status": null,
            "created": "2021-12-24 16:40:36",
            "modified": "2021-12-24 16:40:36",
            "download_url": "{{ $page.apiHost }}/10104801/documents/download/1010104801001648871?api_tmp_token=6997a679567ea299251c9d13b3d658a2&client_id=v_xuanfang"
        }
    },
    "info": "success"
}

```

# #项目文档字段说明

## #项目文档重要字段说明

| 字段 | 说明 |

| --- | --- |

| id | 文档ID |

| workspace_id | 项目ID |

| name | 标题 |

| type | 文档类型 |

| folder_id | 文件夹ID |

| creator | 创建人 |

| modifier | 最后修改人 |

| created | 创建时间 |

| modified | 最后修改时间 |

| download_url | 下载链接 |

      ←
      [获取单个图片下载链接](/document/api-doc/API文档/api_reference/attachment/get_image.html) [获取状态流转时间](/document/api-doc/API文档/api_reference/measure/get_life_times.html)
      →
    
