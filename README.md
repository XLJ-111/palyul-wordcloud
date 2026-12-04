# Palyul

## 概览

Palyul是一个有图形化用户界面的词云生成器。



- 易用用户界面
- 支持中文分词
- 中文去停用词

词云生成调用[wordcloud](https://pypi.org/project/wordcloud/)包实现。中文分词调用[jieba](https://pypi.org/project/jieba/)包实现。

![index](img/index.png)

## 来源与授权

本项目基于 Gitee 上的开源项目 **Palyul** 修改而来，不是原创项目：

- 原项目地址：https://gitee.com/coinchiang/palyul
- 原作者：Coin Chiang
- 原项目许可证：[木兰宽松许可证，第 2 版](LICENSE)

依照该许可证第 4 条（分发限制），本目录完整保留原许可证全文与原有版权声明，原项目著作权归原作者所有。

### 本目录的改动

- 新增**输出形状**选项：界面左下 `Shape` 一行可在 `Rectangle`（矩形，原行为）与 `Ellipse`（椭圆）之间切换
- `Width` / `Height` 在两个形状下都表示外接框尺寸；选择椭圆时四个角不参与排字，图形轮廓为椭圆
- `Mask` 模式下形状由所加载的蒙版图决定，`Shape` 选项会自动变灰

## 依赖

依赖包如下，其中有关pyinstaller的包非必须。

```
altgraph==0.17.4
contourpy==1.2.1
cycler==0.12.1
fonttools==4.53.0
jieba==0.42.1
kiwisolver==1.4.5
matplotlib==3.9.0
numpy==2.0.0
packaging==24.1
pefile==2023.2.7
pillow==10.3.0
pyinstaller==6.8.0
pyinstaller-hooks-contrib==2024.7
pyparsing==3.1.2
python-dateutil==2.9.0.post0
pywin32-ctypes==0.2.2
setuptools==70.1.0
six==1.16.0
ttkbootstrap==1.10.1
wordcloud==1.9.3
```

自动安装：

```shell
pip install -r requirements.txt
```

## 使用

### 方式一：运行源代码

下载源码并安装依赖包后：

```shell
python3 src/main.py
```

### 方式二：可执行文件

使用Pyinstaller打包了Windows可执行文件，可在Windows 10及更新系统使用。请参看本项目[发行版](https://gitee.com/coinchiang/palyul/releases)。

## 用法

- 加载文本->调整参数->[加载蒙版]->生成预览->导出词云
- `Basic`模式生成矩形词云，`Mask`模式基于蒙版图片生成词云
- `Shape`可选`Rectangle`（矩形）或`Ellipse`（椭圆）
- 文本文件应为`txt`格式，蒙版图片应为`png`格式，导出图片为`png`格式

用户界面操作逻辑简单，选项具有自解释性，不再赘述。