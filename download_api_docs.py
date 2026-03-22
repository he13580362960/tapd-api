#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
TAPD API 文档下载和本地化处理脚本

功能：
1. 解析 api_reference.md 文件中的 API 链接
2. 将 HTML 格式的 API 文档转换为 Markdown 并保存到本地
3. 修改 api_reference.md 中的跳转地址为本地文件路径
"""

import os
import re
import requests
import time
import sys
import argparse
from urllib.parse import urlparse, unquote
from pathlib import Path

# 配置
BASE_DIR = Path(r"D:\workspace\Trae\tapd-api-docs")
DOCS_DIR = BASE_DIR / "docs"
API_REFERENCE_FILE = BASE_DIR / "api_reference.md"
NEW_API_REFERENCE_FILE = BASE_DIR / "api_reference_local.md"

# 请求配置
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8",
    "Accept-Language": "zh-CN,zh;q=0.9,en;q=0.8",
}


def fetch_html(url, max_retries=3):
    """获取 HTML 内容，带重试机制"""
    for attempt in range(max_retries):
        try:
            response = requests.get(url, headers=HEADERS, timeout=30)
            response.raise_for_status()
            response.encoding = "utf-8"
            return response.text
        except Exception as e:
            print(f"  尝试 {attempt + 1}/{max_retries} 失败: {e}")
            if attempt < max_retries - 1:
                time.sleep(2**attempt)  # 指数退避
            else:
                print(f"  无法获取: {url}")
                return None
    return None


def html_to_markdown(html_content):
    """简单将 HTML 转换为 Markdown"""
    try:
        from bs4 import BeautifulSoup

        soup = BeautifulSoup(html_content, "html.parser")

        # 移除 script 和 style 标签
        for tag in soup(["script", "style", "nav", "footer"]):
            tag.decompose()

        # 获取标题
        title = ""
        title_tag = soup.find("title")
        if title_tag:
            title = title_tag.get_text().strip()

        # 获取主要内容区域（尝试常见的内容选择器）
        content_selectors = [
            "main",
            "article",
            ".content",
            ".main-content",
            ".api-doc",
            ".document",
            "#content",
            ".markdown-body",
        ]

        main_content = None
        for selector in content_selectors:
            main_content = soup.select_one(selector)
            if main_content:
                break

        if not main_content:
            main_content = soup.find("body") or soup

        # 简单的 HTML 到 Markdown 转换
        md_lines = []

        if title:
            md_lines.append(f"# {title}\n")

        # 处理各个元素
        for elem in main_content.descendants:
            if elem.name:
                text = elem.get_text(strip=True)
                if not text:
                    continue

                if elem.name == "h1":
                    md_lines.append(f"\n# {text}\n")
                elif elem.name == "h2":
                    md_lines.append(f"\n## {text}\n")
                elif elem.name == "h3":
                    md_lines.append(f"\n### {text}\n")
                elif elem.name == "h4":
                    md_lines.append(f"\n#### {text}\n")
                elif elem.name == "p":
                    # 处理链接
                    for a in elem.find_all("a"):
                        href = a.get("href", "")
                        link_text = a.get_text(strip=True)
                        if href and not href.startswith("#"):
                            a.replace_with(f"[{link_text}]({href})")

                    # 处理代码
                    for code in elem.find_all("code"):
                        code_text = code.get_text()
                        code.replace_with(f"`{code_text}`")

                    p_text = elem.get_text()
                    if p_text.strip():
                        md_lines.append(f"{p_text}\n")
                elif elem.name == "pre":
                    code_text = elem.get_text()
                    md_lines.append(f"\n```\n{code_text}\n```\n")
                elif elem.name == "ul":
                    for li in elem.find_all("li", recursive=False):
                        li_text = li.get_text(strip=True)
                        md_lines.append(f"- {li_text}\n")
                    md_lines.append("\n")
                elif elem.name == "ol":
                    for idx, li in enumerate(elem.find_all("li", recursive=False), 1):
                        li_text = li.get_text(strip=True)
                        md_lines.append(f"{idx}. {li_text}\n")
                    md_lines.append("\n")
                elif elem.name == "table":
                    md_lines.append("\n")
                    rows = elem.find_all("tr")
                    for row in rows:
                        cells = row.find_all(["td", "th"])
                        row_text = " | ".join(
                            cell.get_text(strip=True) for cell in cells
                        )
                        md_lines.append(f"| {row_text} |\n")
                        # 添加表头分隔符
                        if row == rows[0]:
                            md_lines.append(
                                "|" + "|".join([" --- " for _ in cells]) + "|\n"
                            )
                    md_lines.append("\n")

        # 清理并返回
        md_content = "\n".join(md_lines)
        # 合并多个空行
        md_content = re.sub(r"\n{3,}", "\n\n", md_content)

        return md_content

    except ImportError:
        print("  警告: 未安装 BeautifulSoup4，使用简单文本提取")
        # 简单的文本提取
        import html

        text = re.sub(r"<[^>]+>", "", html_content)
        text = html.unescape(text)
        return text
    except Exception as e:
        print(f"  HTML 转 Markdown 失败: {e}")
        return None


def extract_api_links(md_content):
    """从 Markdown 内容中提取 API 链接"""
    # 匹配 Markdown 链接格式: [文本](URL)
    pattern = r"\[([^\]]+)\]\((https?://[^\)]+)\)"
    matches = re.findall(pattern, md_content)

    apis = []
    for text, url in matches:
        # 只处理 TAPD API 文档链接
        if "open.tapd.cn" in url and "api_reference" in url:
            apis.append({"text": text, "url": url})

    return apis


def get_local_path(url):
    """根据 URL 生成本地文件路径"""
    parsed = urlparse(url)
    path_parts = parsed.path.strip("/").split("/")

    # 过滤掉空部分和无效的 URL
    path_parts = [p for p in path_parts if p]

    if not path_parts:
        return None

    # 提取 api_reference 之后的部分
    try:
        api_ref_index = path_parts.index("api_reference")
        relative_parts = path_parts[api_ref_index + 1 :]
    except ValueError:
        # 如果找不到 api_reference，使用最后两部分
        relative_parts = path_parts[-2:] if len(path_parts) >= 2 else path_parts

    # 如果没有有效部分，返回 None
    if not relative_parts:
        return None

    # 将 .html 替换为 .md
    if relative_parts[-1].endswith(".html"):
        relative_parts[-1] = relative_parts[-1].replace(".html", ".md")

    return DOCS_DIR / Path(*relative_parts)


def get_relative_link(local_path, base_file):
    """获取从 base_file 到 local_path 的相对链接"""
    try:
        rel_path = local_path.relative_to(BASE_DIR)
        return "./" + str(rel_path).replace("\\", "/")
    except ValueError:
        return str(local_path)


def download_api_docs(apis):
    """下载 API 文档并保存为 Markdown"""
    print(f"\n开始下载 {len(apis)} 个 API 文档...")

    success_count = 0
    fail_count = 0

    for i, api in enumerate(apis, 1):
        print(f"\n[{i}/{len(apis)}] {api['text']}")
        print(f"  URL: {api['url']}")

        # 获取本地路径
        local_path = get_local_path(api["url"])
        if local_path is None:
            print(f"  [SKIP] 无效URL，跳过")
            fail_count += 1
            continue
        print(f"  本地路径: {local_path}")

        # 检查是否已存在
        if local_path.exists():
            print(f"  已存在，跳过")
            api["local_path"] = local_path
            success_count += 1
            continue

        # 获取 HTML
        html_content = fetch_html(api["url"])
        if not html_content:
            fail_count += 1
            continue

        # 转换为 Markdown
        md_content = html_to_markdown(html_content)
        if not md_content:
            fail_count += 1
            continue

        # 创建目录
        local_path.parent.mkdir(parents=True, exist_ok=True)

        # 添加来源信息
        header = f"""# {api["text"]}

> **来源**: [{api["url"]}]({api["url"]})  
> **获取时间**: {time.strftime("%Y-%m-%d %H:%M:%S")}

---

"""

        # 保存文件
        try:
            with open(local_path, "w", encoding="utf-8") as f:
                f.write(header + md_content)
            print(f"  [OK] 保存成功")
            api["local_path"] = local_path
            success_count += 1
        except Exception as e:
            print(f"  [FAIL] 保存失败: {e}")
            fail_count += 1

        # 添加延迟，避免请求过快
        time.sleep(0.5)

    print(f"\n下载完成: 成功 {success_count} 个, 失败 {fail_count} 个")
    return success_count, fail_count


def update_api_reference(apis):
    """更新 api_reference.md 中的链接为本地路径"""
    print("\n开始更新 api_reference.md 中的链接...")

    # 读取原始文件
    with open(API_REFERENCE_FILE, "r", encoding="utf-8") as f:
        content = f.read()

    # 替换链接
    update_count = 0
    for api in apis:
        if "local_path" not in api:
            continue

        old_url = api["url"]
        new_link = get_relative_link(api["local_path"], API_REFERENCE_FILE)

        # 替换链接
        old_pattern = f"]({old_url})"
        new_pattern = f"]({new_link})"

        if old_pattern in content:
            content = content.replace(old_pattern, new_pattern)
            update_count += 1
            print(f"  更新: {api['text']} -> {new_link}")

    # 保存新文件
    with open(NEW_API_REFERENCE_FILE, "w", encoding="utf-8") as f:
        f.write(content)

    print(f"\n[OK] 已生成新文件: {NEW_API_REFERENCE_FILE}")
    print(f"  更新了 {update_count} 个链接")

    return update_count


def main():
    """主函数"""
    # 解析命令行参数
    parser = argparse.ArgumentParser(description="TAPD API 文档下载和本地化处理")
    parser.add_argument("-y", "--yes", action="store_true", help="自动确认，无需交互")
    parser.add_argument(
        "--dry-run", action="store_true", help="仅显示要下载的链接，不实际下载"
    )
    args = parser.parse_args()

    print("=" * 60)
    print("TAPD API 文档下载和本地化处理")
    print("=" * 60)

    # 检查必要库
    try:
        from bs4 import BeautifulSoup
    except ImportError:
        print("\n提示: 建议安装 beautifulsoup4 以获得更好的转换效果")
        print("  pip install beautifulsoup4 lxml")

    # 创建 docs 目录
    DOCS_DIR.mkdir(exist_ok=True)
    print(f"\n文档保存目录: {DOCS_DIR}")

    # 读取 api_reference.md
    print(f"\n读取: {API_REFERENCE_FILE}")
    with open(API_REFERENCE_FILE, "r", encoding="utf-8") as f:
        md_content = f.read()

    # 提取 API 链接
    apis = extract_api_links(md_content)
    print(f"找到 {len(apis)} 个 API 链接")

    if not apis:
        print("未找到任何 API 链接，请检查文件格式")
        return

    # 显示前 5 个链接
    print("\n前 5 个 API:")
    for api in apis[:5]:
        print(f"  - {api['text']}: {api['url']}")

    # 仅显示模式
    if args.dry_run:
        print(f"\n[干运行模式] 共找到 {len(apis)} 个 API 链接，不执行下载")
        return

    # 确认是否继续
    if not args.yes:
        try:
            confirm = input(f"\n是否开始下载这 {len(apis)} 个 API 文档? (y/n): ")
            if confirm.lower() != "y":
                print("已取消")
                return
        except EOFError:
            # 非交互环境，默认继续
            print(f"\n[非交互环境] 自动开始下载 {len(apis)} 个 API 文档...")
    else:
        print(f"\n[自动模式] 开始下载 {len(apis)} 个 API 文档...")

    # 下载文档
    success_count, fail_count = download_api_docs(apis)

    if success_count == 0:
        print("\n没有成功下载任何文档，退出")
        return

    # 更新链接
    update_count = update_api_reference(apis)

    print("\n" + "=" * 60)
    print("处理完成!")
    print(f"  - 成功下载: {success_count} 个")
    print(f"  - 下载失败: {fail_count} 个")
    print(f"  - 链接更新: {update_count} 个")
    print(f"\n生成的文件:")
    print(f"  - API 文档: {DOCS_DIR}")
    print(f"  - 新的索引: {NEW_API_REFERENCE_FILE}")
    print("=" * 60)


if __name__ == "__main__":
    main()
