from PIL import Image
from wordcloud import WordCloud, STOPWORDS
import numpy as np
import jieba
import sys
import os


class Controller():

    def __init__(self):
        self.view = None

    def setMask(self, options, maskPath):
        options.mask = np.array(Image.open(maskPath))

    def setStopwords(self, options, stopwordsPath):
        options.stopwords = set(STOPWORDS)
        if not options.Chinese:
            return
        words = open(stopwordsPath, encoding='utf-8').read().split('\n')
        for word in words:
            options.stopwords.add(word)

    def processChineseText(text, stopwords):
        words = jieba.lcut(text)
        validWords = []
        for word in words:
            if not (word in stopwords) and len(word) > 1:
                validWords.append(word)

        return ' '.join(validWords)

    def setText(self, options, textPath):
        text = open(textPath, encoding='utf-8').read()
        if options.Chinese:
            options.text = Controller.processChineseText(text, options.stopwords)
        else:
            options.text = text

    def initWC(self, options):
        return WordCloud(
            font_path=options.fontPath,
            width=options.size[0],
            height=options.size[1],
            mask=options.mask,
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

    def generateWC(self, options):
        wc = self.initWC(options)
        wc.generate(options.text)
        wc.to_file(getPyinstallerFilePath('resource/img/display.png'))

def getPyinstallerFilePath(relativePath):
        try:
            # PyInstaller creates a temp folder and stores path in _MEIPASS
            base_path = sys._MEIPASS
        except Exception:
            base_path = os.path.abspath(".")
 
        return os.path.join(base_path, relativePath.replace('/', '\\'))