# 项目集批量关联/取消关联、修改授权范围项目

> **来源**: [https://open.tapd.cn/document/api-doc/API文档/api_reference/program/program_relate_workspace.html](https://open.tapd.cn/document/api-doc/API文档/api_reference/program/program_relate_workspace.html)  
> **获取时间**: 2026-03-10 15:22:07

---

# 开放平台文档

- SDK 方法名nodeJspythongolang

- 获取项目成员列表curl 使用 Basic Auth 鉴权调用示例返回结果

- nodeJs

- python

- golang

- curl 使用 Basic Auth 鉴权调用示例

- 返回结果

# #说明

项目集批量关联/取消关联、修改授权范围项目

# #url

`https://api.tapd.cn/program/program_relate_workspace`

# #支持格式

JSON/XML（默认JSON格式）

# #HTTP请求方式

POST

# #请求参数

| 字段名 | 必选 | 类型及范围 | 说明 |

| --- | --- | --- | --- |

| workspace_id | 是 | integer | 项目集 id |

| action | 是 | string | 可选值：bind/unbind，分表表示关联、取消关联 |

| relate_workspace_ids | 是 | string | 关联/取消关联的项目id |

| auth | 否 | string | 项目授权，unbind时本参数不生效，非必填，默认为全部，可选值[create_story,create_bug,edit_story,edit_bug] |

# #调用示例及返回结果

## #获取项目成员列表

### #curl 使用 Basic Auth 鉴权调用示例

`curl -u 'api_user:api_password' -d 'workspace_id=xxx&relate_workspace_ids=id1,id2,id3&action=bind"}' 'https://api.tapd.cn/program/program_relate_workspace'`

### #返回结果

```
{"status":1,"data":"ok","info":"success"}

```

      ←
      [根据视图id获取项目集视图工作项列表](/document/api-doc/API文档/api_reference/workspace/get_workitem_list_by_view_id.html) [项目集批量关联/取消关联业务对象](/document/api-doc/API文档/api_reference/program/program_bind_entities.html)
      →
    
