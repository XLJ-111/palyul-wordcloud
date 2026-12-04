from wordcloud import WordCloud, STOPWORDS
from PIL import Image, ImageDraw
import numpy as np

import jieba

from model import Options
from util import getPath

class Controller():

    def __init__(self):
        self.view = None
        self.options = None

    def setMask(self, maskPath):
        self.options.mask = np.array(Image.open(maskPath))

    def setStopwords(self, stopwordsPath):
        self.options.stopwords = set(STOPWORDS)
        if not self.options.Chinese:
            return
        words = open(stopwordsPath, encoding='utf-8').read().split('\n')
        for word in words:
            self.options.stopwords.add(word)

    def processChineseText(text, stopwords):
        words = jieba.lcut(text)
        validWords = []
        for word in words:
            if not (word in stopwords) and len(word) > 1:
                validWords.append(word)

        return ' '.join(validWords)

    def setText(self, textPath):
        text = open(textPath, encoding='utf-8').read()
        if self.options.Chinese:
            self.options.text = Controller.processChineseText(text, self.options.stopwords)
        else:
            self.options.text = text

    def resetOptions(self):
        self.options = Options()

    def resolveMask(self, options):
        # 用户自己加载的蒙版优先级最高
        if options.mask is not None:
            return options.mask

        if options.shape == 'Ellipse':
            return Controller.makeEllipseMask(options.size)

        return None

    @staticmethod
    def makeEllipseMask(size):
        # wordcloud 的约定：255（白）表示不可画字，0（黑）表示可以画字
        width, height = size
        mask = Image.new('L', (width, height), 255)
        ImageDraw.Draw(mask).ellipse((0, 0, width - 1, height - 1), fill=0)
        return np.array(mask)

    def initWC(self, options):
        return WordCloud(
            font_path=options.fontPath,
            width=options.size[0],
            height=options.size[1],
            mask=self.resolveMask(options),
            scale=options.scale,
            min_font_size=options.minFontSize,
            max_font_size=options.maxFontSize,
            stopwords=options.stopwords,
            colormap=options.colormap,
            repeat=options.repeat,
            max_words=options.maxWords,
            background_color=options.backgroundColor,
            mode=options.mode,
            contour_width=options.contour[0],
            contour_color=options.contour[1],
        )

    def generateWC(self):
        wc = self.initWC(self.options)
        wc.generate(self.options.text)
        wc.to_file(getPath('../resource/img/display.png'))
    
    