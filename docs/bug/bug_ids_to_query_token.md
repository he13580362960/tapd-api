# 转换缺陷ID成列表queryToken

> **来源**: [https://open.tapd.cn/document/api-doc/API文档/api_reference/bug/bug_ids_to_query_token.html](https://open.tapd.cn/document/api-doc/API文档/api_reference/bug/bug_ids_to_query_token.html)  
> **获取时间**: 2026-03-10 15:20:36

---

# 开放平台文档

- 说明

- SDK 方法名nodeJspythongolang

- url

- 支持格式

- HTTP 请求方式

- 请求数限制

- 请求参数

- 调用示例及返回结果把缺陷ID 1010104801102653321,1010104801085527301 转换成 queryToken 及返回列表链接

- 重要字段说明返回字段字段说明

- nodeJs

- python

- golang

- 把缺陷ID 1010104801102653321,1010104801085527301 转换成 queryToken 及返回列表链接

- 返回字段字段说明

## #说明

把一批缺陷ID转换成页面能用的 QueryToken

## #url

`https://api.tapd.cn/bugs/ids_to_query_token`

## #支持格式

JSON/XML（默认JSON格式）

## #HTTP 请求方式

POST

## #请求数限制

为了保证页面显示效果，建议ID数量不超过500

## #请求参数

| 字段名 | 必选 | 类型及范围 | 说明 |

| --- | --- | --- | --- |

| workspace_id | 是 | integer | 项目ID |

| ids | 是 | string | 缺陷ID，使用英文逗号 , 做分隔 |

## #调用示例及返回结果

### #把缺陷ID 1010104801102653321,1010104801085527301 转换成 queryToken 及返回列表链接

#### #curl 使用 Basic Auth 鉴权调用示例

`curl -u 'api_user:api_password' -d 'workspace_id=10104801&ids=1010104801102653321,1010104801085527301' 'https://api.tapd.cn/bugs/ids_to_query_token'`

# #

#### #返回结果

```
{
    "status": 1,
    "data": {
        "queryToken": "71ab88eeb45d084d8fbc85686a0d2399",
        "href": "http://www.tapd.cn/tapd_fe/10104801/bug/list?page=1&queryToken=71ab88eeb45d084d8fbc85686a0d2399"
    },
    "info": "success"
}

```

## #重要字段说明

### #返回字段字段说明

| 字段 | 说明 |

| --- | --- |

| queryToken | 列表queryToken |

| href | 对应的TAPD缺陷列表链接 |

      ←
      [获取缺陷关联的需求ID](/document/api-doc/API文档/api_reference/bug/get_related_stories.html) [过滤条件转换成列表queryToken](/document/api-doc/API文档/api_reference/bug/filter_to_query_token.html)
      →
    
