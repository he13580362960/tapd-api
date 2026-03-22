# 获取单个附件下载链接

> **来源**: [https://open.tapd.cn/document/api-doc/API文档/api_reference/attachment/get_one_attachment.html](https://open.tapd.cn/document/api-doc/API文档/api_reference/attachment/get_one_attachment.html)  
> **获取时间**: 2026-03-10 15:21:47

---

# 开放平台文档

- SDK 方法名nodeJspythongolang

- curl 使用 Basic Auth 鉴权调用示例

- curl 使用 OAuth Access Token 鉴权调用示例

- 返回结果

- 返回字段说明

- nodeJs

- python

- golang

# #说明

获取单个附件下载链接

# #url

`https://api.tapd.cn/attachments/down`

# #支持格式

JSON/XML（默认JSON格式）

# #HTTP请求方式

GET

# #请求数限制

- 每次只能请求一个附件的下载链接，下载链接默认有效时间300s

# #请求参数

| 字段名 | 必选 | 类型及范围 | 说明 |

| --- | --- | --- | --- |

| workspace_id | 是 | integer | 项目ID |

| id | 是 | integer | 附件ID |

# #调用示例及返回结果

## #curl 使用 Basic Auth 鉴权调用示例

`curl -u 'api_user:api_password' 'https://api.tapd.cn/attachments/down?workspace_id=10104801&id=1210104801000028203'`

## #curl 使用 OAuth Access Token 鉴权调用示例

## #返回结果

```
{
    "status": 1,
    "data": {
        "Attachment": {
            "id": "1210104801000028203",
            "type": "wiki_description",
            "entry_id": "6100014242115511668",
            "filename": "OneDrive.mp4",
            "description": null,
            "content_type": "video/mp4",
            "created": "2021-04-08 15:51:27",
            "workspace_id": "10104801",
            "owner": "anyechen",
            "download_url": "http://file.tapd.oa.com/attachments/tmp_download/ca30fd7a50e4b9bae194424307b10949?salt=acadb52e4c397fe3f3f1e1c12372d938&time=163642746"
        }
    },
    "info": "success"
}

```

# #字段说明

## #返回字段说明

| 字段 | 说明 |

| --- | --- |

| id | 附件ID |

| type | 业务对象类型 |

| entry_id | 业务对象的id |

| filename | 文件名 |

| description | 附件描述 |

| content_type | 文件类型 |

| created | 创建时间 |

| workspace_id | 项目id |

| owner | 附件上传人 |

| download_url | 下载链接 |

      ←
      [获取附件](/document/api-doc/API文档/api_reference/attachment/get_attachments.html) [获取单个图片下载链接](/document/api-doc/API文档/api_reference/attachment/get_image.html)
      →
    
