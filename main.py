from src.all_process import AccessWechatArticle


if __name__=="__main__":
    AWA = AccessWechatArticle()
    screen_text = '''请输入数字键！
        数字键1: 获取公众号主页链接
        数字键2: 获取公众号已发布的文章列表 
        数字键3: 下载公众号文章内容 (默认下载 "文章列表" 中的所有文章)
        数字键4: 同功能3, 另外获取每篇文章的 "阅读量"、"点赞数"等信息
                 (请注意请求间隔，若请求太多太快可能会触发封禁!!)
        输入其他任意字符退出!'''
    screen_text += ('\n        \u6570\u5b57\u952e5: \u6839\u636e\u6587\u7ae0\u94fe\u63a5\u4e0b\u8f7d\u5355\u7bc7\u6587\u7ae0'
                    '\n        \u6570\u5b57\u952e6: \u6839\u636e\u53d1\u5e03\u65f6\u95f4\u8303\u56f4\u83b7\u53d6\u6587\u7ae0')

    print('欢迎使用, ' + screen_text)
    while True:
        text = str(input('请输入功能数字: '))

        if text == '1':
            screen_text1 = '########## 该功能为获取公众号主页链接。##########\n' + \
                           '########## 请输入公众号下已发布的任意一篇文章的链接。##########\n' + \
                           '请输入文章链接：'
            temporary_url = (input(screen_text1) or 'https://mp.weixin.qq.com/s/4r_LKJu0mOeUc70ZZXK9LA')
            AWA.get_public_main_link(temporary_url)
            
            input("按回车键继续...")
            print('\n' + screen_text)

        elif text == '2':
            screen_text21 = '\n########## 以下内容需要用到fiddler工具 ##########\n' + \
                            ' (1) 在微信客户端打开步骤1获取到的链接,\n' + \
                            ' (2) 在fiddler中查看——主机地址为https://mp.weixin.qq.com, URL地址为: /mp/profile_ext?acti\n' + \
                            ' (3) 选中此项后按快捷键: Ctrl+U 复制该网址到剪贴板, 将内容粘贴到此处\n' + \
                            '请输入复制的链接(づ￣ 3￣)づ：'
            access_token = input(screen_text21)
            screen_text22 = '\n########## 获取指定页数的文章列表 ##########\n' + \
                            '一页文章数量约 15 篇, 请根据实际情况估算 (即: input * 15 = 文章数量)\n' + \
                            '例如: 获取前3页的文章列表, 请输入 3 \n' + \
                            '      公众号下全部文章列表, 请输入: 0  (注意: 若输入0, 全部列表可能需要较长时间, 视文章数量而定)\n' + \
                            '      公众号下第2页到第5页的文章列表, 请输入 2-5 \n' + \
                            '请输入需要下载的页数(默认: 1): '            
            pages = input(screen_text22) or '1'
            if '-' in pages:
                pages = pages.split('-')
                pages_start = int(pages[0])
                pages_end = int(pages[1])
                AWA.get_article_list(access_token, pages_start, pages_end)
            else:
                pages = int(pages)
                AWA.get_article_list(access_token, pages)

            input("按回车键继续...")
            print('\n' + screen_text)

        elif text == '3':   # 该功能不需要token
            screen_text31 = '\n########## 保存公众号文章内容 ##########\n' + \
                            '输入: 已下载文章列表的公众号名称 (例如: 研招网资讯) 或 公众号的一篇文章链接 \n' + \
                            '(若当前会话已执行过步骤2, 可按回车跳过)\n' + \
                            '请输入: '
            nickname = input(screen_text31)
            AWA.save_article_content(str(nickname))
            
            input("按回车键继续...")
            print('\n' + screen_text)

        elif text == '4':
            screen_text41 = '\n########## 保存公众号文章详情 ##########\n' + \
                            '以下内容需要用到fiddler工具, 参考步骤2将 URL地址 粘贴到此处\n' + \
                            '请输入复制的链接(づ￣ 3￣)づ: '
            access_token = input(screen_text41)
            AWA.save_article_details(access_token)
            
            input("按回车键继续...")
            print('\n未成功获取的链接已保存到本地。' + '\n' + screen_text)

        elif text == '5':
            article_url = input(
                '\n########## \u4e0b\u8f7d\u5355\u7bc7\u516c\u4f17\u53f7\u6587\u7ae0 ##########\n'
                '\u8bf7\u8f93\u5165\u9700\u8981\u4e0b\u8f7d\u7684\u5fae\u4fe1\u516c\u4f17\u53f7\u6587\u7ae0\u94fe\u63a5\uff1a'
            ).strip()
            AWA.save_single_article(article_url)

            input("\u6309\u56de\u8f66\u952e\u7ee7\u7eed...")
            print('\n' + screen_text)

        elif text == '6':
            access_token = input(
                '\n########## \u6309\u53d1\u5e03\u65f6\u95f4\u8303\u56f4\u83b7\u53d6\u6587\u7ae0 ##########\n'
                '\u8bf7\u7c98\u8d34 Fiddler \u83b7\u53d6\u7684 /mp/profile_ext \u94fe\u63a5\uff1a'
            ).strip()
            start_date = input('\u8bf7\u8f93\u5165\u5f00\u59cb\u65e5\u671f\uff08\u4f8b\u5982 2026-01-01\uff09\uff1a').strip()
            end_date = input('\u8bf7\u8f93\u5165\u7ed3\u675f\u65e5\u671f\uff08\u4f8b\u5982 2026-01-31\uff09\uff1a').strip()
            download_content = (input('\u662f\u5426\u540c\u65f6\u4e0b\u8f7d\u6587\u7ae0\u6b63\u6587\uff1f(Y/n)\uff1a').strip().lower() or 'y') != 'n'
            download_details = (input('\u662f\u5426\u83b7\u53d6\u9605\u8bfb\u91cf\u3001\u70b9\u8d5e\u6570\u7b49\u4e92\u52a8\u6570\u636e\uff1f(y/N)\uff1a').strip().lower() or 'n') == 'y'
            AWA.get_articles_by_date(access_token, start_date, end_date, download_content, download_details)

            input("\u6309\u56de\u8f66\u952e\u7ee7\u7eed...")
            print('\n' + screen_text)

        else:
            print('\n已成功退出！')
            break


