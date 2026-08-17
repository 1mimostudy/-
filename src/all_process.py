"""
    汇总所有流程
"""
import os
from pathlib import Path

# 设置 Playwright 浏览器路径为项目本地目录
project_root = Path(__file__).parent.parent  # 获取项目根目录
playwright_browsers_path = project_root / '.venv' / '.playwright-browsers'
# Only override Playwright's default browser path when local Chromium exists.
local_chromium = list(playwright_browsers_path.glob('chromium_headless_shell*/**/chrome-headless-shell.exe'))
if local_chromium:
    os.environ['PLAYWRIGHT_BROWSERS_PATH'] = str(playwright_browsers_path)

from src.core.base_spider import BaseSpider
from src.core.wechat_funcs import ArticleDetail
from src.storage.save_to_excel import SaveToExcel
from src.utils.tools import *
from src.storage.save_to_html import SaveWebpageToHtml
import os
from bs4 import BeautifulSoup


class AccessWechatArticle:
    def __init__(self):
        self.base_spider = BaseSpider()     # 获取主页链接
        self.article_detail = ArticleDetail()   # 共用微信token
        self.nickname: str = None
        self.public_token_link: str = None

    def get_public_main_link(self, article_url):
        """
            获取文章的公共号主页链接
        """
        content = self.base_spider.get_an_article(article_url)
        if content['content_flag'] == 1:
            self.base_spider.format_content(content['content'])
            self.nickname = self.base_spider.nickname       # 供后续使用
            public_main_link = self.base_spider.public_main_link
            print(f'公众号名称：{self.nickname}\n公众号主页: ↘ ↘ ↘ ↘\n{public_main_link}')
            print('将此链接 （￣︶￣）↗ ↗ ↗ ↗ 粘贴发送到 "微信PC端-文件传输助手"')
        else:
            print('获取文章内容失败')
            return None

    def get_article_list(self, public_token_link, page_start, page_end=1):
        """
            代码请求获取文章列表
        """
        # 检查输入参数是否合法
        access_token = self.article_detail.format_raw_link(public_token_link)
        if not access_token:
            print('请检查输入参数是否正确')
            return None
        print('参数齐全，开始获取文章信息，默认状态获取全部文章')
        self.public_token_link = public_token_link  # 供其他功能使用
        # 获取文章列表 [[temproary_page, local_time, create_time, article_title, content_cover, content_url, format_url]]
        list_info = None    
        try:
            if page_start == 0 and page_end == 1:
                list_info = self.article_detail.whole_article_list(0,0)
            elif page_start > page_end and page_end == 1:
                print('防呆输入，已自动交换页码')
                list_info = self.article_detail.whole_article_list(page_end, page_start)
            else:
                list_info = self.article_detail.whole_article_list(page_start, page_end)
        except:
            print('获取文章列表失败')

        # 保存操作, 先获取公众号名称
        if self.nickname is None and list_info is not None:
            # 获取公众号名称
            article_url = list_info[0][6]
            content = self.base_spider.get_an_article(article_url)
            if content['content_flag'] == 1:
                self.base_spider.format_content(content['content'])
                self.nickname = self.base_spider.nickname
        elif self.nickname is not None:
            print('已检测到公众号名称: ' + self.nickname + '\n')
        else:
            print('未获取到文章列表, 请检查!!!')
            return None
        
        # 存储文章列表到excel
        if list_info is not None:
            # 创建公众号数据存储路径
            nickname_path = set_nickname_path(self.nickname)
            # 实例化存储对象
            save_to_excel = SaveToExcel(nickname_path)
            # 数据表头
            article_list_columns = ['临时页码', '本地保存时间', '文章发布时间', '文章标题', \
                                    '文章封面链接', '文章原始链接（直接访问会提示验证）', '文章直连链接']  # 列名
            # 保存数据
            save_to_excel.save_article_content(save_to_excel.article_raw_path, article_list_columns, list_info)
            print('文章列表保存成功')
            return None
        else:
            print('未获取到文章列表, 请检查!!!')
            return None

    def save_article_content(self, nickname=None):
        """
            保存已有的文章列表内容
            输入：
                公众号名称(如已获取过主页链接, 则跳过输入)
                默认认为已获取文章列表
            输出：
                无(文章内容保存到Excel文件中)
        """
        if nickname == '' and self.nickname is None:
            print('检测到当前会话未涉及公众号信息获取操作!!!')
            print('请输入需要保存的公众号名称')
            return None
        elif nickname == '' and self.nickname is not None:
            print('已检测到公众号名称: ' + self.nickname + '\n')
            nickname = self.nickname    # 设定公众号名称为局部变量
        else:
            print('当前输入公众号名称: ' + nickname + '\n')
            self.nickname = nickname    # 设定公众号名称为全局变量

        
        # 创建公众号数据存储路径
        nickname_path = set_nickname_path(self.nickname)
        # 读取文章列表
        article_list = SaveToExcel(nickname_path).read_article_list()
        if article_list is None:
            print('请先获取文章列表, 并确认已保存文章列表到Excel文件中, 再执行此操作')
            return None
        
        # 错误文章列表
        article_error_list = []
        # 遍历文章列表, 保存文章内容
        for article in article_list:
            # 文章发布日期
            create_time = article[2]
            # 文章标题
            article_title = article[3]

            # 文章直连链接
            article_url = article[6]
            # 创建文章数据存储路径
            article_path = set_article_path(nickname_path, create_time, article_title)
            
            # 保存html内容到本地
            save_flag = SaveWebpageToHtml().save_webpage_with_resources(article_url, article_path)
            if save_flag:
                # 文章内容保存成功, 读取内容后更新excel
                # 读取html内容
                html_path = os.path.join(article_path, 'index.html')
                with open(html_path, 'r', encoding='utf-8') as f:
                    html_content = f.read()

                # 获取文章创建时间
                try:
                    createTime_match = re.search(r"var createTime = '(.*?)'.*", html_content)
                    if createTime_match:
                        createTime = createTime_match.group(1)
                        # 修改文章创建时间
                        article[2] = createTime

                        # 解析并提取文本
                        soup = BeautifulSoup(html_content, 'lxml')
                        # 将文字内容转换为列表形式
                        original_texts = soup.getText().split('\n')  # 将页面所有的文本内容提取，并转为列表形式
                        format_texts = list(filter(lambda x: bool(x.strip()), original_texts))  # filter() 函数可以根据指定的函数对可迭代对象进行过滤
                        # 添加文本内容到指定文章列表数据中
                        article.append(str(format_texts))
                        
                        # 实例化存储对象
                        save_to_excel = SaveToExcel(nickname_path)
                        # 数据表头
                        article_list_columns = ['临时页码', '本地保存时间', '文章发布时间', '文章标题', \
                                        '文章封面链接', '文章原始链接（直接访问会提示验证）', '文章直连链接', '文章内容']  # 列名
                        # 保存数据 - 注意：需要将 article 包装成二维列表格式
                        article_list_savepath = save_to_excel.article_contents_path
                        save_to_excel.save_article_content(article_list_savepath, article_list_columns, [article])
                        print('文章 ' + article_title + ' 保存成功')
                    else:
                        print(f'⚠️  警告: 未能从HTML中提取创建时间，保留原有时间 - 文章: {article_title}')
                        article_list.remove(article)    # 删除当前文章
                        article_error_list.append(article)
                except Exception as e:
                    print(f'⚠️  警告: 提取创建时间时出错，保留原有时间 - 文章: {article_title}, 错误: {str(e)}')
                    article_list.remove(article)    # 删除当前文章
                    article_error_list.append(article)
                
                
            else:
                print('文章内容保存失败')
                print('文章标题: ' + article_title)
                print('文章链接: ' + article_url)
                article_list.remove(article)    # 删除当前文章
                article_error_list.append(article)

        # 实例化存储对象
        save_to_excel = SaveToExcel(nickname_path)
        # 数据表头
        article_list_columns = ['临时页码', '本地保存时间', '文章发布时间', '文章标题', \
                        '文章封面链接', '文章原始链接（直接访问会提示验证）', '文章直连链接']  # 列名
        # 保存数据
        article_list_savepath = save_to_excel.article_error_path
        save_to_excel.save_article_content(article_list_savepath, article_list_columns, article_error_list)

    def save_article_details(self, public_token_link):
        """
            功能描述：
                保存文章的详情数据
            输入：
                微信客户端token
            输出：
                无(文章详情保存到Excel文件中)
        """
        # 检查输入参数是否合法
        access_token = self.article_detail.format_raw_link(public_token_link)
        if not access_token:
            print('请检查输入参数是否正确')
            return None
        print('参数齐全，开始获取文章信息，默认状态获取全部文章')

        # 使用token获取公众号名称
        nickname = self.article_detail.get_detail_nickname()
        # 创建公众号数据存储路径
        nickname_path = set_nickname_path(self.nickname)

        # 实例化存储对象
        save_to_excel = SaveToExcel(nickname_path)
        article_list_path = save_to_excel.article_raw_path      # 文章列表路径

        # 读取文章列表
        article_list = save_to_excel.read_article_list()
        if article_list is None:
            print('请先获取文章列表, 并确认已保存文章列表到Excel文件中, 再执行此操作')
            return None
        
        article_error_list = []
        # 遍历文章列表, 保存文章内容
        for article in article_list:
            # 获取文章内容
            content = self.base_spider.get_an_article(article[6])
            if content['content_flag'] == 1:  # 检查文章内容是否获取成功
                article_content = self.base_spider.format_content(content['content'])
                # 修改文章创建时间
                article[2] = article_content['createTime']
                # 添加格式化后的文章内容
                article.append(str(article_content['format_texts']))
                # 获取文章详情, 仅当文章内容没问题时执行
                article_detail = self.article_detail.get_detail_content(article[5], article[3], content['content'])
                if article_detail is None: article.append('******文章详情获取失败!!!*******')
                else: article.extend(article_detail)    # 批量添加文章详情
            else:
                # print(f'获取文章内容失败, 文章链接: {article[6]}')
                article_list.remove(article)    # 删除当前文章
                article_error_list.append(article)


        # 保存文章内容
        article_list_columns = ['临时页码', '本地保存时间', '文章发布时间', '文章标题', \
                                '文章封面链接', '文章原始链接（直接访问会提示验证）', '文章直连链接', '文章内容', \
                                '阅读量', '点赞数', '转发数', '在看数', '评论数', '评论点赞数']  # 列名
        article_list_savepath = save_to_excel.article_details_path
        save_to_excel.save_article_content(article_list_savepath, article_list_columns, article_list)

        # 保存错误文章列表
        article_list_columns = ['临时页码', '本地保存时间', '文章发布时间', '文章标题', \
                                '文章封面链接', '文章原始链接（直接访问会提示验证）', '文章直连链接']  # 列名
        article_list_savepath = save_to_excel.article_error_path
        save_to_excel.save_article_content(article_list_savepath, article_list_columns, article_error_list)

    def save_single_article(self, article_url):
        """Download one WeChat article from its public article URL."""
        if not article_url or 'mp.weixin.qq.com/' not in article_url:
            print('\u8bf7\u8f93\u5165\u6709\u6548\u7684\u5fae\u4fe1\u516c\u4f17\u53f7\u6587\u7ae0\u94fe\u63a5')
            return None

        article = self._download_one_article(article_url)
        if article is None:
            return None

        print(f'\u5355\u7bc7\u6587\u7ae0\u4fdd\u5b58\u6210\u529f\uff1a{article[3]}')
        return article

    def get_articles_by_date(self, public_token_link, start_date, end_date, download_content=True, download_details=False):
        """Get an article list by publish date and optionally download its content."""
        from datetime import datetime

        try:
            start = datetime.strptime(start_date, '%Y-%m-%d').date()
            end = datetime.strptime(end_date, '%Y-%m-%d').date()
        except ValueError:
            print('\u65e5\u671f\u683c\u5f0f\u9519\u8bef\uff0c\u8bf7\u4f7f\u7528 YYYY-MM-DD\uff0c\u4f8b\u5982 2026-01-31')
            return None

        if start > end:
            start, end = end, start
            print('\u68c0\u6d4b\u5230\u5f00\u59cb\u65e5\u671f\u665a\u4e8e\u7ed3\u675f\u65e5\u671f\uff0c\u5df2\u81ea\u52a8\u4ea4\u6362')

        start_date = start.isoformat()
        end_date = end.isoformat()
        try:
            access_token = self.article_detail.format_raw_link(public_token_link)
        except (KeyError, IndexError):
            print('\u94fe\u63a5\u7f3a\u5c11 __biz\u3001uin\u3001key \u6216 pass_ticket\uff0c\u8bf7\u7c98\u8d34 Fiddler \u4e2d\u7684 /mp/profile_ext \u94fe\u63a5')
            return None

        if not access_token:
            print('\u8bf7\u68c0\u67e5\u8f93\u5165\u53c2\u6570\u662f\u5426\u6b63\u786e')
            return None

        list_info = self.article_detail.article_list_by_date(start_date, end_date)
        if not list_info:
            return None

        content = self.base_spider.get_an_article(list_info[0][6])
        if content['content_flag'] != 1:
            print('\u65e0\u6cd5\u8bc6\u522b\u516c\u4f17\u53f7\u540d\u79f0\uff0c\u505c\u6b62\u4fdd\u5b58')
            return None
        article_content = self.base_spider.format_content(content['content'])
        if article_content is None:
            print('\u65e0\u6cd5\u89e3\u6790\u6587\u7ae0\u4fe1\u606f\uff0c\u505c\u6b62\u4fdd\u5b58')
            return None

        self.nickname = self.base_spider.nickname
        nickname_path = set_nickname_path(self.nickname)
        save_to_excel = SaveToExcel(nickname_path)
        article_list_columns = [
            '\u4e34\u65f6\u9875\u7801', '\u672c\u5730\u4fdd\u5b58\u65f6\u95f4', '\u6587\u7ae0\u53d1\u5e03\u65f6\u95f4', '\u6587\u7ae0\u6807\u9898',
            '\u6587\u7ae0\u5c01\u9762\u94fe\u63a5', '\u6587\u7ae0\u539f\u59cb\u94fe\u63a5\uff08\u76f4\u63a5\u8bbf\u95ee\u4f1a\u63d0\u793a\u9a8c\u8bc1\uff09', '\u6587\u7ae0\u76f4\u8fde\u94fe\u63a5'
        ]
        save_to_excel.save_article_content(
            save_to_excel.article_raw_path, article_list_columns, list_info
        )
        print('\u65f6\u95f4\u8303\u56f4\u5185\u7684\u6587\u7ae0\u5217\u8868\u4fdd\u5b58\u6210\u529f')

        if download_details:
            self._save_article_details_for_rows(list_info, save_to_excel, article_list_columns)

        if not download_content:
            return list_info

        error_articles = []
        success_count = 0
        consecutive_failures = 0
        for article in list_info:
            if self._download_one_article(article[6], article) is None:
                error_articles.append(article)
                consecutive_failures += 1
                if consecutive_failures >= 3:
                    print('\u8fde\u7eed 3 \u7bc7\u6587\u7ae0\u5931\u8d25\uff0c\u5df2\u505c\u6b62\u6279\u91cf\u4e0b\u8f7d\uff0c\u8bf7\u68c0\u67e5\u5fae\u4fe1\u9a8c\u8bc1\u6216 Playwright \u73af\u5883')
                    break
            else:
                success_count += 1
                consecutive_failures = 0

        if error_articles:
            save_to_excel.save_article_content(
                save_to_excel.article_error_path,
                article_list_columns,
                error_articles
            )
        print(f'\u65f6\u95f4\u8303\u56f4\u6293\u53d6\u5b8c\u6210\uff0c\u6210\u529f {success_count} \u7bc7\uff0c\u5931\u8d25 {len(error_articles)} \u7bc7')
        return list_info

    def _save_article_details_for_rows(self, article_rows, save_to_excel, article_list_columns):
        """Save read/like/share/comment metrics for the selected date-range rows."""
        detail_columns = article_list_columns + [
            '\u6587\u7ae0\u5185\u5bb9', '\u9605\u8bfb\u91cf', '\u70b9\u8d5e\u6570', '\u8f6c\u53d1\u6570',
            '\u5728\u770b\u6570', '\u8bc4\u8bba', '\u8bc4\u8bba\u70b9\u8d5e\u6570'
        ]
        detail_rows = []
        error_articles = []
        consecutive_failures = 0

        for source_article in article_rows:
            article = list(source_article)
            article_url = article[6]
            if article_url.startswith('http://mp.weixin.qq.com/'):
                article_url = 'https://' + article_url[len('http://'):]

            content = self.base_spider.get_an_article(article_url)
            if content['content_flag'] != 1:
                error_articles.append(source_article)
                consecutive_failures += 1
            else:
                try:
                    parsed_content = self.base_spider.format_content(content['content'])
                    if parsed_content is None:
                        raise ValueError('article content parse failed')

                    article[2] = parsed_content['createTime']
                    article[3] = parsed_content['article_title']
                    article.append(str(parsed_content['format_texts']))
                    metrics = self.article_detail.get_detail_content(
                        article[5], article[3], content['content']
                    )
                    if metrics is None:
                        raise ValueError('article metrics request failed')

                    article.extend(metrics)
                    detail_rows.append(article)
                    consecutive_failures = 0
                except Exception as error:
                    print(f'\u6587\u7ae0\u4e92\u52a8\u6570\u636e\u83b7\u53d6\u5931\u8d25\uff1a{article[3]}\uff0c\u539f\u56e0\uff1a{error}')
                    error_articles.append(source_article)
                    consecutive_failures += 1

            if consecutive_failures >= 3:
                print('\u8fde\u7eed 3 \u7bc7\u4e92\u52a8\u6570\u636e\u83b7\u53d6\u5931\u8d25\uff0c\u5df2\u505c\u6b62\uff0c\u8bf7\u66f4\u65b0 Fiddler \u4f1a\u8bdd\u94fe\u63a5\u540e\u91cd\u8bd5')
                break

        if detail_rows:
            save_to_excel.save_article_content(
                save_to_excel.article_details_path,
                detail_columns,
                detail_rows
            )

        if error_articles:
            save_to_excel.save_article_content(
                save_to_excel.article_error_path,
                article_list_columns,
                error_articles
            )

        print(f'\u4e92\u52a8\u6570\u636e\u83b7\u53d6\u5b8c\u6210\uff0c\u6210\u529f {len(detail_rows)} \u7bc7\uff0c\u5931\u8d25 {len(error_articles)} \u7bc7')
        return detail_rows

    def _download_one_article(self, article_url, article_row=None):
        """Shared helper for the newly added single-article and date-range modes."""
        from datetime import datetime

        if article_url.startswith('http://mp.weixin.qq.com/'):
            article_url = 'https://' + article_url[len('http://'):]

        content = self.base_spider.get_an_article(article_url)
        if content['content_flag'] != 1:
            print(f'\u6587\u7ae0\u83b7\u53d6\u5931\u8d25\uff1a{article_url}')
            return None

        article_content = self.base_spider.format_content(content['content'])
        if article_content is None:
            print(f'\u6587\u7ae0\u89e3\u6790\u5931\u8d25\uff1a{article_url}')
            return None

        self.nickname = article_content['nickname']
        nickname_path = set_nickname_path(self.nickname)
        create_time = article_content['createTime']
        article_title = article_content['article_title']
        article_path = set_article_path(nickname_path, create_time, article_title)

        if not SaveWebpageToHtml().save_webpage_with_resources(article_url, article_path):
            print(f'\u6587\u7ae0\u7f51\u9875\u4fdd\u5b58\u5931\u8d25\uff1a{article_title}')
            return None

        if article_row is None:
            soup = BeautifulSoup(content['content'], 'lxml')
            cover_meta = soup.find('meta', property='og:image')
            cover_url = cover_meta.get('content', '') if cover_meta else ''
            local_time = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            article = [
                1, local_time, create_time, article_title, cover_url,
                article_content['article_link'], article_url
            ]
        else:
            article = list(article_row)
            article[2] = create_time
            article[3] = article_title

        article.append(str(article_content['format_texts']))
        save_to_excel = SaveToExcel(nickname_path)
        article_columns = [
            '\u4e34\u65f6\u9875\u7801', '\u672c\u5730\u4fdd\u5b58\u65f6\u95f4', '\u6587\u7ae0\u53d1\u5e03\u65f6\u95f4', '\u6587\u7ae0\u6807\u9898',
            '\u6587\u7ae0\u5c01\u9762\u94fe\u63a5', '\u6587\u7ae0\u539f\u59cb\u94fe\u63a5\uff08\u76f4\u63a5\u8bbf\u95ee\u4f1a\u63d0\u793a\u9a8c\u8bc1\uff09',
            '\u6587\u7ae0\u76f4\u8fde\u94fe\u63a5', '\u6587\u7ae0\u5185\u5bb9'
        ]
        save_to_excel.save_article_content(
            save_to_excel.article_contents_path, article_columns, [article]
        )
        return article

