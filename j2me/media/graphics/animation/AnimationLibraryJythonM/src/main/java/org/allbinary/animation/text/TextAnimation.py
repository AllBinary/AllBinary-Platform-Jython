# -*- coding: utf-8 -*-
#
# AllBinary Open License Version 1
# Copyright (c) 2011 AllBinary
# 
# By agreeing to this license you and any business entity you represent are
# legally bound to the AllBinary Open License Version 1 legal agreement.
# 
# You may obtain the AllBinary Open License Version 1 legal agreement from
# AllBinary or the root directory of AllBinary's AllBinary Platform repository.
# 
# Created By: Travis Berthelot
#  
# Generated Code Do Not Modify
# package org.allbinary.animation.text

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import java_index_of, java_trim, java_new_string, java_string_call, java_parse_int
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.animation.IndexedAnimation import IndexedAnimation
from ab.org.allbinary.graphics.font.UpdateMyFontInterface import UpdateMyFontInterface


@java_inherited_overloads
class TextAnimation(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(IndexedAnimation, UpdateMyFontInterface))
    fontTextureOffset = True
    def _java_defaults(self):
        vars(self).setdefault("updateMyFontProcessor", None)
        vars(self).setdefault("myFontProcessor", None)
        vars(self).setdefault("textArrayP", None)
        vars(self).setdefault("anchor", 0)
        vars(self).setdefault("fontHeight", 0)
        vars(self).setdefault("offsetY", 0)
        vars(self).setdefault("textChangeListener", None)
        vars(self).setdefault("hasTextAlpha", False)

    def _init_fields(self):
        from ab.org.allbinary.graphics.Anchor import Anchor
        from ab.org.allbinary.graphics.font.UpdateMyFontProcessor import UpdateMyFontProcessor
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        self.updateMyFontProcessor = UpdateMyFontProcessor(self)
        self.myFontProcessor = self.updateMyFontProcessor
        self.textArrayP = StringUtil.getInstance().ONE_EMPTY_STRING_ARRAY
        self.anchor = Anchor.TOP_LEFT
        self.fontHeight = 0
        self.offsetY = 0
        self.textChangeListener = TextChangeListener.getInstance()
        if "hasTextAlpha" not in vars(self): self.hasTextAlpha = False
    

    @staticmethod
    def isFontTextureOffset():
        return TextAnimation.fontTextureOffset
    

    @staticmethod
    @java_hints(fontTextureOffset="bool")
    def setFontTextureOffset(fontTextureOffset):
        TextAnimation.fontTextureOffset = fontTextureOffset
    

    @java_hints(text="str", animationBehavior="AnimationBehavior")
    def __init__(self, text, animationBehavior):
        TextAnimation._java_defaults(self)
        from ab.org.allbinary.animation.AnimationBehavior import AnimationBehavior
        super(TextAnimation, self).__init__(animationBehavior)
        TextAnimation._init_fields(self)
        self.setText(text)
    

    @java_hints(graphics="Graphics")
    def updateMeasurement(self, graphics):
        from ab.org.allbinary.animation.text.TextChangeListener import TextChangeListener
        from ab.javax.microedition.lcdui.Font import Font
        from ab.javax.microedition.lcdui.Graphics import Graphics
        from ab.org.allbinary.graphics.font.MyFontProcessor import MyFontProcessor
        from ab.org.allbinary.graphics.threed.SWTJOGLProcessor import SWTJOGLProcessor
        font = graphics.getFont()
        self.fontHeight = font.getHeight()
        adjustedFontHeight = java_d2i(-float(self.fontHeight) * 2.00)
        self.offsetY = (adjustedFontHeight if TextAnimation.fontTextureOffset and java_predicate(SWTJOGLProcessor.getInstance(), "isJOGL") else 0)
        self.textChangeListener.onMeasure()
        self.textChangeListener = TextChangeListener.getInstance()
        self.myFontProcessor = MyFontProcessor.getInstance()
    

    # throws Exception
    def nextFrame(self):
        pass
    

    @java_hints(graphics="Graphics", x="int", y="int")
    def paintXY(self, graphics, x, y):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        self.myFontProcessor.process(graphics)
        self.paintXYNoUpdate(graphics, x, y)
    

    @java_hints(alpha="int")
    def setAlpha(self, alpha):
        java_super_call(super(TextAnimation, self), "setAlpha", alpha)
        self.hasTextAlpha = True
    

    @java_hints(graphics="Graphics", x="int", y="int")
    def paintXYNoUpdate(self, graphics, x, y):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        if not (self.hasTextAlpha) or self.alphaP >= 255:
            self.basicSetColorUtil.setBasicColorP3(graphics, self.getBasicColorP(), self.getColor())
            self.drawLines(graphics, x, y)
        elif self.alphaP > 0:
            previousColor = graphics.getColor()
            try:
                color = (((((self.alphaP) << ((24) & 31)) + 0x80000000) % 0x100000000 - 0x80000000)) | (self.getColor() & 0x00ffffff)
                self.basicSetColorUtil.setBasicColorP3(graphics, self.getBasicColorP(), color)
                self.drawLines(graphics, x, y)
            finally:
                graphics.setColor(previousColor)
    

    @java_hints(graphics="Graphics", x="int", y="int")
    def drawLines(self, graphics, x, y):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        size = len(self.textArrayP)
        for index in range(0, size):
            graphics.drawString(self.textArrayP[index], x, (_jw if [_jw for _jw in (y + self.offsetY + (index * self.fontHeight),)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), self.anchor)
    

    @java_hints(text="str", textChangeListener="TextChangeListener")
    def setTextWithOnMeasure(self, text, textChangeListener):
        self.setText(text)
        self.textChangeListener = textChangeListener
    

    @java_hints(text="str")
    def setText(self, text):
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        list_ = BasicArrayListD()
        if len(text) > 0:
            index = 0
            startIndex = 0
            endIndex = 0
            while index >= 0:
                startIndex = index
                index = java_index_of(text, '\n', startIndex)
                endIndex = index
                if index < 0:
                    endIndex = len(text)
                list_.add(java_substring(text, startIndex, endIndex))
                if index < 0:
                    break
                index = index + 1 if index != 2147483647 else -2147483648
        if list_.size() > 0:
            textArray = [None] * (list_.size())
            size = list_.size()
            for index in range(0, size):
                textArray[index] = list_.get(index)
            self.textArrayP = textArray
        else:
            self.textArrayP = StringUtil.getInstance().ONE_EMPTY_STRING_ARRAY
        self.myFontProcessor = self.updateMyFontProcessor
    

    def getTextArray(self):
        return self.textArrayP
    

    def getFontHeight(self):
        return self.fontHeight
# from javax.microedition.lcdui.Font import Font
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.animation.AnimationBehavior import AnimationBehavior
# from org.allbinary.graphics.Anchor import Anchor
# from org.allbinary.graphics.font.MyFontProcessor import MyFontProcessor
# from org.allbinary.graphics.font.UpdateMyFontProcessor import UpdateMyFontProcessor
# from org.allbinary.graphics.threed.SWTJOGLProcessor import SWTJOGLProcessor
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
from ab.org.allbinary.animation.text.TextChangeListener import TextChangeListener


