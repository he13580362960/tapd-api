# 锁定迭代

> **来源**: [https://open.tapd.cn/document/api-doc/API文档/api_reference/iteration/lock_iteration.html](https://open.tapd.cn/document/api-doc/API文档/api_reference/iteration/lock_iteration.html)  
> **获取时间**: 2026-03-10 15:20:45

---

# 说明 | 开放平台文档

# #说明

锁定迭代

# #url

`https://api.tapd.cn/iterations/lock_iteration`

# #支持格式

JSON/XML（默认JSON格式）

# #HTTP请求方式

POST

# #请求数限制

一次锁定一个迭代

# #请求参数

| 字段名 | 必选 | 类型及范围 | 说明 |

| --- | --- | --- | --- |

| iteration_id | 是 | integer | 迭代ID |

| workspace_id | 是 | integer | 项目ID |

| lock_types | 否 | string | 锁定对象。取值 __ALL_STORY__ / __ALL_BUG__ 。多个使用英文逗号分隔，比如 lock_types=__ALL_STORY__,__ALL_BUG__ |

# #调用示例及返回结果

## #在项目下锁定迭代

### #curl 使用 Basic Auth 鉴权调用示例

`curl -u 'api_user:api_password' -d 'workspace_id=10104801&iteration_id=1010104801000723579' 'https://api.tapd.cn/iterations/lock_iteration'`

### #返回结果

```
{
    "status": 1,
    "data": "lock 1010104801000723579 successfully",
    "info": "success"
}

```

      ←
      [修改迭代仪表盘自定义卡片内容](/document/api-doc/API文档/api_reference/iteration/update_custom_dash_board_content.html) [解锁迭代](/document/api-doc/API文档/api_reference/iteration/unlock_iteration.html)
      →
    
