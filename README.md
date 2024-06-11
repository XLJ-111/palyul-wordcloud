# Palyul

## 介绍

Palyul（白玉）是一个简单包装了Python wordcloud库的，有图形化用户界面的的词云生成器。

![alt text](img/image.png)

## 安装教程

### 方式一：执行源代码

下载本项目仓库中源代码文件，使用Python解释器运行即可：

```
python3 main.py
```

你可能需要手动安装以下第三方库：

- wordcloud
- ttkbootstrap
- jieba

```
pip install wordcloud ttkbootstrap jieba
```


### 方式二：运行打包好的可执行文件

本项目使用pyinstaller打包生成了Windows可执行文件，无需安装但体积较大，需要Windows 10及以上系统来运行它。你可以下载[palyul.exe(61.9MB)](https://gitee.com/coinchiang/palyul/tree/master/release/palyul.exe)。

## 使用说明

1. 点击“菜单 > 文件 > 加载文本”，在弹出的对话框中选择加载文本文件（txt格式）。

    ![alt text](img/image-1.png)

2. 切换“模式”和“语言”。

    ![alt text](img/image-2.png)

    若选择“蒙版”模式，必须要通过“菜单 > 文件 > 加载蒙版”来设定蒙版图片（png格式）

3. 调整词云参数。

    - 基础模式可用选项：
        
        - 宽度
        - 高度
        - 缩放
        - 字体最小尺寸
        - 字体最大尺寸
        - 颜色组合
        - 词重复
        - RGBA模式
    
    - 蒙版模式可用选项：

        - 缩放
        - 字体最小尺寸
        - 字体最大尺寸
        - 颜色组合
        - 词重复
        - RGBA模式
        - 描边宽度（仅当非RGBA模式有效）
        - 描边颜色（仅当非RGBA模式有效）

    说明：蒙版模式必须加载蒙版。除长度和宽度必须同时给出（如果设定的话）以外，所有选项都可以留空以保持默认。

4. 点击“生成”按钮，稍等片刻可在右下侧看到预览。

    - 基础模式
    ![alt text](img/image-3.png)

    - 蒙版模式
    ![alt text](img/image-5.png)

5. 满意的话可以导出为图片（png格式）。

    ![alt text](img/image-6.png)
    RGBA的好处是可以做没有背景的图片：
    ![alt text](img/image-8.png)

## 注意

- 本项目仅用于学习，软件图标未获得授权，不得商用。