from PIL import Image
from wordcloud import WordCloud, STOPWORDS
import numpy as np
import jieba
import shutil
from model import Options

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

    def generateWC(self):
        wc = self.initWC(self.options)
        wc.generate(self.options.text)
        wc.to_file('../resource/img/display.png')
    
    def saveAs(self, filename):
        shutil.copy('../resource/img/display.png', filename)