# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2022 AllBinary 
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

from ab.java.lang.JavaRuntimeStatic import java_equals
from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.animation.IndexedAnimation import IndexedAnimation
from ab.org.allbinary.game.input.event.RawKeyEventListener import RawKeyEventListener
from ab.org.allbinary.graphics.font.UpdateMyFontInterface import UpdateMyFontInterface
from ab.org.allbinary.animation.text.TextInterface import TextInterface


@java_inherited_overloads
class CustomTextBoxIndexedAnimation(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(IndexedAnimation, RawKeyEventListener, UpdateMyFontInterface, TextInterface))
    def _java_defaults(self):
        vars(self).setdefault("customTextBox", None)
        vars(self).setdefault("lastText", None)
        vars(self).setdefault("hasChanged", False)
        vars(self).setdefault("textChangeListener", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        if "customTextBox" not in vars(self): self.customTextBox = None
        self.lastText = StringUtil.getInstance().INIT_STRING
        self.hasChanged = True
        self.textChangeListener = TextChangeListener.getInstance()
    

    @java_hints(customTextBox="CustomTextBox")
    def __init__(self, customTextBox):
        CustomTextBoxIndexedAnimation._java_defaults(self)
        from ab.org.allbinary.animation.AnimationBehavior import AnimationBehavior
        from ab.org.allbinary.graphics.form.item.CustomTextBox import CustomTextBox
        super(CustomTextBoxIndexedAnimation, self).__init__(AnimationBehavior.getInstance())
        CustomTextBoxIndexedAnimation._init_fields(self)
        self.customTextBox = customTextBox
    

    @java_hints(basicColor="BasicColor")
    def setBasicColorP(self, basicColor):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        self.customTextBox.getTextFieldItem().setForegroundBasicColorP(basicColor)
    

    @java_hints(basicColor="BasicColor")
    def setBackgroundBasicColorP(self, basicColor):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        self.customTextBox.getTextFieldItem().setBackgroundBasicColorP(basicColor)
    

    @java_hints(text="str", textChangeListener="TextChangeListener")
    def setTextWithOnMeasure(self, text, textChangeListener):
        self.setText(text)
        self.textChangeListener = textChangeListener
    

    @java_hints(graphics="Graphics")
    def updateMeasurement(self, graphics):
        from ab.org.allbinary.animation.text.TextChangeListener import TextChangeListener
        from ab.javax.microedition.lcdui.Font import Font
        from ab.javax.microedition.lcdui.Graphics import Graphics
        font = graphics.getFont()
        self.textChangeListener.onMeasure()
        self.textChangeListener = TextChangeListener.getInstance()
    

    @java_hints(text="str")
    def setText(self, text):
        if self.lastText != text or (text is not None and not (java_equals(text, self.getText()))):
            self.hasChanged = True
            self.lastText = text
            self.customTextBox.getTextFieldItem().setString(text)
    

    def getText(self):
        return self.customTextBox.getTextFieldItem().getString()
    

    @java_hints(keyCode="int", deviceId="int", repeated="bool")
    def onEventRaw(self, keyCode, deviceId, repeated):
        self.customTextBox.onEventRaw(keyCode, deviceId, repeated)
    

    def getFontHeight(self):
        return self.customTextBox.getTextFieldItem().getFontHeight()
    

    @java_hints(graphics="Graphics", x="int", y="int")
    def paintXY(self, graphics, x, y):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        self.customTextBox.paintXY(graphics, x, y)
    

    @java_hints(graphics="Graphics", x="int", y="int", z="int")
    def paintThreedXYZ(self, graphics, x, y, z):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        pass
    

    def getWidth(self):
        return java_super_call(super(CustomTextBoxIndexedAnimation, self), "getWidth")
# from javax.microedition.lcdui.Font import Font
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.animation.AnimationBehavior import AnimationBehavior
# from org.allbinary.graphics.color.BasicColor import BasicColor
# from org.allbinary.graphics.form.item.CustomTextBox import CustomTextBox
# from org.allbinary.logic.string.StringUtil import StringUtil
from ab.org.allbinary.animation.text.TextChangeListener import TextChangeListener


