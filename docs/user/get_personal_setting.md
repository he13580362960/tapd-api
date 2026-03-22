# 获取用户个人配置

> **来源**: [https://open.tapd.cn/document/api-doc/API文档/api_reference/user/get_personal_setting.html](https://open.tapd.cn/document/api-doc/API文档/api_reference/user/get_personal_setting.html)  
> **获取时间**: 2026-03-10 15:22:33

---

# 说明 | 开放平台文档

# #说明

获取用户个人配置

# #url

`https://api.tapd.cn/users/get_personal_setting`

# #支持格式

JSON/XML（默认JSON格式）

# #HTTP请求方式

GET

# #请求参数

| 字段名 | 必选 | 类型及范围 | 说明 |

| --- | --- | --- | --- |

| workspace_id | 是 | integer | 公司ID |

| nick | 是 | string | 用户唯一标识 |

# #调用示例及返回结果

## #获取用户个人配置

### #curl 使用 Basic Auth 鉴权调用示例

`curl -u 'api_user:api_password' 'https://api.tapd.cn/users/get_personal_setting?workspace_id=48464494&nick="ocenhu"'`

### #返回结果

```
{
    "status": 1,
    "data": {
        "language": "zh_CN",
        "message_setting": [
            {
                "type": "LETTER_STORY",
                "disable": [
                    "LETTER_STORY_FOLLOW_UPDATE"
                ],
                "enable": [
                    "LETTER_STORY_FOLLOW_UPDATE_STATUS",
                    "LETTER_STORY_FOLLOW_DELETE",
                    "LETTER_STORY_FOLLOW_ADD_COMMENT"
                ]
            },
            {
                "type": "WX_STORY",
                "disable": [
                    "WX_STORY_FOLLOW_UPDATE"
                ],
                "enable": [
                    "WX_STORY_FOLLOW_UPDATE_STATUS",
                    "WX_STORY_FOLLOW_DELETE",
                    "WX_STORY_FOLLOW_ADD_COMMENT"
                ]
            },
            {
                "type": "MAIL_TASK",
                "disable": [],
                "enable": [
                    "MAIL_TASK_FOLLOW_UPDATE",
                    "MAIL_TASK_FOLLOW_UPDATE_STATUS",
                    "MAIL_TASK_FOLLOW_DELETE",
                    "MAIL_TASK_FOLLOW_ADD_COMMENT"
                ]
            },
            {
                "type": "LETTER_TASK",
                "disable": [],
                "enable": [
                    "LETTER_TASK_FOLLOW_UPDATE",
                    "LETTER_TASK_FOLLOW_UPDATE_STATUS",
                    "LETTER_TASK_FOLLOW_DELETE",
                    "LETTER_TASK_FOLLOW_ADD_COMMENT"
                ]
            },
            {
                "type": "WX_TASK",
                "disable": [],
                "enable": [
                    "WX_TASK_FOLLOW_UPDATE",
                    "WX_TASK_FOLLOW_UPDATE_STATUS",
                    "WX_TASK_FOLLOW_DELETE",
                    "WX_TASK_FOLLOW_ADD_COMMENT"
                ]
            },
            {
                "type": "MAIL_BUG",
                "disable": [],
                "enable": [
                    "MAIL_BUG_FOLLOW_UPDATE",
                    "MAIL_BUG_FOLLOW_UPDATE_STATUS",
                    "MAIL_BUG_FOLLOW_DELETE",
                    "MAIL_BUG_FOLLOW_ADD_COMMENT"
                ]
            },
            {
                "type": "LETTER_BUG",
                "disable": [],
                "enable": [
                    "LETTER_BUG_FOLLOW_UPDATE",
                    "LETTER_BUG_FOLLOW_UPDATE_STATUS",
                    "LETTER_BUG_FOLLOW_DELETE",
                    "LETTER_BUG_FOLLOW_ADD_COMMENT"
                ]
            },
            {
                "type": "WX_BUG",
                "disable": [],
                "enable": [
                    "WX_BUG_FOLLOW_UPDATE",
                    "WX_BUG_FOLLOW_UPDATE_STATUS",
                    "WX_BUG_FOLLOW_DELETE",
                    "WX_BUG_FOLLOW_ADD_COMMENT"
                ]
            },
            {
                "type": "MAIL_ITEM",
                "disable": [],
                "enable": [
                    "MAIL_ITEM_FOLLOW_UPDATE",
                    "MAIL_ITEM_FOLLOW_UPDATE_STATUS",
                    "MAIL_ITEM_FOLLOW_DELETE",
                    "MAIL_ITEM_FOLLOW_ADD_COMMENT"
                ]
            },
            {
                "type": "LETTER_ITEM",
                "disable": [],
                "enable": [
                    "LETTER_ITEM_FOLLOW_UPDATE",
                    "LETTER_ITEM_FOLLOW_UPDATE_STATUS",
                    "LETTER_ITEM_FOLLOW_DELETE",
                    "LETTER_ITEM_FOLLOW_ADD_COMMENT"
                ]
            },
            {
                "type": "WX_ITEM",
                "disable": [],
                "enable": [
                    "WX_ITEM_FOLLOW_UPDATE",
                    "WX_ITEM_FOLLOW_UPDATE_STATUS",
                    "WX_ITEM_FOLLOW_DELETE",
                    "WX_ITEM_FOLLOW_ADD_COMMENT"
                ]
            },
            {
                "type": "MAIL_STORY",
                "disable": [
                    "MAIL_STORY_FOLLOW_UPDATE",
                    "MAIL_STORY_FOLLOW_UPDATE_STATUS",
                    "MAIL_STORY_FOLLOW_DELETE",
                    "MAIL_STORY_FOLLOW_ADD_COMMENT"
                ],
                "enable": []
            }
        ]
    },
    "info": "success"
}

```

# #返回字段说明

| 字段 | 说明 |

| --- | --- |

| language | 当前用户设置的系统语种 |

| type | 类别 |

| enable | 该类别下启用的功能项 |

| disable | 该类别下禁用的功能项 |

# #返回值说明

| 返回值 | 说明 |

| --- | --- |

| LETTER_STORY | 关注人需要收到站内信，当需求 |

| WX_STORY | 关注人需要收到公众号消息，当需求 |

| MAIL_STORY | 关注人需要收到邮件，当需求 |

| MAIL_TASK | 关注人需要收到邮件，当任务 |

| LETTER_TASK | 关注人需要收到站内信，当任务 |

| WX_TASK | 关注人需要收到公众号消息，当任务 |

| MAIL_BUG | 关注人需要收到邮件，当缺陷 |

| WX_BUG | 关注人需要收到公众号消息，当缺陷 |

| LETTER_BUG | 关注人需要收到站内信，当缺陷 |

| MAIL_ITEM | 关注人需要收到邮件，当工作项 |

| LETTER_ITEM | 关注人需要收到站内信，当工作项 |

| WX_ITEM | 关注人需要收到公众号消息，当工作项 |

      ←
      [获取角色ID对照关系](/document/api-doc/API文档/api_reference/user/get_roles.html) [获取当前用户需求视图列表](/document/api-doc/API文档/api_reference/user/get_user_view_list.html)
      →
    
