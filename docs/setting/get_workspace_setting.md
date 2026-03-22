# 获取项目配置开关

> **来源**: [https://open.tapd.cn/document/api-doc/API文档/api_reference/setting/get_workspace_setting.html](https://open.tapd.cn/document/api-doc/API文档/api_reference/setting/get_workspace_setting.html)  
> **获取时间**: 2026-03-10 15:22:30

---

# 开放平台文档

- SDK 方法名nodeJspythongolang

- 获取项目配置开关curl 使用 Basic Auth 鉴权调用示例返回结果

- nodeJs

- python

- golang

- curl 使用 Basic Auth 鉴权调用示例

- 返回结果

# #说明

获取项目配置开关

# #url

`https://api.tapd.cn/settings/get_workspace_setting`

# #支持格式

JSON/XML（默认JSON格式）

# #HTTP请求方式

GET

# #请求数限制

默认所有

# #请求参数

| 字段名 | 必选 | 类型及范围 | 说明 | 特殊规则 |

| --- | --- | --- | --- | --- |

| workspace_id | 是 | integer | 项目ID |  |

| type | 是 | string | 配置名称（is_enabled_story_category 是否启用需求分类树，workspace_metrology 工时单位） |  |

# #调用示例及返回结果

## #获取项目配置开关

### #curl 使用 Basic Auth 鉴权调用示例

`curl -u 'api_user:api_password' 'https://api.tapd.cn/settings/get_workspace_setting?workspace_id=10104801&type=workspace_metrology'`

### #返回结果

```
{
    "status": 1,
    "data": {
        "workspace_metrology": "day"
    },
    "info": "success"
}

```

# #参数 type 取值说明

| 字段 | 说明 |

| --- | --- |

| is_enabled_story_category | 是否启用需求分类树（1启用，0未启用 ） |

| workspace_metrology | 工时单位（day 天，hour 小时） |

      ←
      [更新版本接口](/document/api-doc/API文档/api_reference/setting/update_version.html) [获取自定义标签](/document/api-doc/API文档/api_reference/label/query_label.html)
      →
    
