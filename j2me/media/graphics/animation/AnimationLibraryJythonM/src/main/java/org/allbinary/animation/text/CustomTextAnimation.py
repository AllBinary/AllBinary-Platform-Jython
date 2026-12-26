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
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.animation.text.TextAnimation import TextAnimation
from ab.org.allbinary.animation.text.TextInterface import TextInterface


@java_inherited_overloads
class CustomTextAnimation(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(TextAnimation, TextInterface))
    def _java_defaults(self):
        vars(self).setdefault("fontDebugFactory", None)
        vars(self).setdefault("fontSize", 0)
        vars(self).setdefault("font", None)
        vars(self).setdefault("lastText", None)
        vars(self).setdefault("hasChanged", False)
        vars(self).setdefault("textWidth", 0)

    def _init_fields(self):
        from ab.org.allbinary.graphics.font.FontDebugFactory import FontDebugFactory
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        self.fontDebugFactory = FontDebugFactory.getInstance()
        if "fontSize" not in vars(self): self.fontSize = 0
        if "font" not in vars(self): self.font = None
        self.lastText = StringUtil.getInstance().INIT_STRING
        self.hasChanged = True
        if "textWidth" not in vars(self): self.textWidth = 0
    

    @java_hints(text="str", fontSize="int", animationBehavior="AnimationBehavior")
    def __init__(self, text, fontSize, animationBehavior):
        CustomTextAnimation._java_defaults(self)
        from ab.javax.microedition.lcdui.Font import Font
        from ab.org.allbinary.animation.AnimationBehavior import AnimationBehavior
        super(CustomTextAnimation, self).__init__(text, animationBehavior)
        CustomTextAnimation._init_fields(self)
        self.fontSize = fontSize
        self.font = Font.getFont(Font.FACE_SYSTEM, Font.STYLE_PLAIN, fontSize)
    

    @java_hints(graphics="Graphics", x="int", y="int")
    def paintXY(self, graphics, x, y):
        from ab.javax.microedition.lcdui.Font import Font
        from ab.javax.microedition.lcdui.Graphics import Graphics
        self.myFontProcessor.process(graphics)
        existingFont = graphics.getFont()
        self.fontDebugFactory.setFont(self.font, graphics)
        java_super_call(super(CustomTextAnimation, self), "paintXYNoUpdate", graphics, x, y)
        self.fontDebugFactory.setFont(existingFont, graphics)
    

    @java_hints(scaleX="float", scaleY="float")
    def setScale(self, scaleX, scaleY):
        from ab.javax.microedition.lcdui.Font import Font
        if scaleX != scaleY:
            raise RuntimeError()
        self.hasChanged = True
        self.font = Font.getFont(Font.FACE_SYSTEM, Font.STYLE_PLAIN, java_d2i((float(self.fontSize) * scaleX)))
    

    @java_hints(text="str", textChangeListener="TextChangeListener")
    def setTextWithOnMeasure(self, text, textChangeListener):
        java_super_call(super(CustomTextAnimation, self), "setTextWithOnMeasure", text, textChangeListener)
    

    @java_hints(text="str")
    def setText(self, text):
        if self.lastText != text:
            self.hasChanged = True
            self.lastText = text
            java_super_call(super(CustomTextAnimation, self), "setText", text)
    

    def getText(self):
        return self.lastText
    

    def getWidth(self):
        if self.hasChanged:
            self.textWidth = self.font.stringWidth(self.textArrayP[0])
            self.hasChanged = False
        return self.textWidth
    

    def getFontHeight(self):
        return self.font.getHeight()
# from javax.microedition.lcdui.Font import Font
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.animation.AnimationBehavior import AnimationBehavior
# from org.allbinary.graphics.font.FontDebugFactory import FontDebugFactory
# from org.allbinary.logic.string.StringUtil import StringUtil


