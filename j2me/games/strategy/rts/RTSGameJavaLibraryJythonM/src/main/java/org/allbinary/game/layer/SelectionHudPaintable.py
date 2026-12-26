# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2003 AllBinary 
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
# package org.allbinary.game.layer

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.graphics.font.UpdateMyFontInterface import UpdateMyFontInterface
from ab.org.allbinary.graphics.paint.InitUpdatePaintable import InitUpdatePaintable


@java_inherited_overloads
class SelectionHudPaintable(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(InitUpdatePaintable, UpdateMyFontInterface))
    def _java_defaults(self):
        vars(self).setdefault("y", 0)
        vars(self).setdefault("primitiveLongUtil", None)
        vars(self).setdefault("updateMyFontProcessor", None)
        vars(self).setdefault("myFontProcessor", None)
        vars(self).setdefault("x", 0)
        vars(self).setdefault("textX", 0)
        vars(self).setdefault("imageX", 0)
        vars(self).setdefault("basicColor", None)
        vars(self).setdefault("color", 0)
        vars(self).setdefault("width", 0)
        vars(self).setdefault("height", 0)
        vars(self).setdefault("name", None)
        vars(self).setdefault("animationInterface", None)
        vars(self).setdefault("backgroundColor", 0)

    def _init_fields(self):
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.animation.NullAnimationFactory import NullAnimationFactory
        from ab.org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
        from ab.org.allbinary.graphics.font.UpdateMyFontProcessor import UpdateMyFontProcessor
        from ab.org.allbinary.input.motion.button.CommonButtons import CommonButtons
        self.y = ((((CommonButtons.getInstance().STANDARD_BUTTON_SIZE + 17) + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
        if "primitiveLongUtil" not in vars(self): self.primitiveLongUtil = None
        self.updateMyFontProcessor = UpdateMyFontProcessor(self)
        self.myFontProcessor = self.updateMyFontProcessor
        if "x" not in vars(self): self.x = 0
        if "textX" not in vars(self): self.textX = 0
        if "imageX" not in vars(self): self.imageX = 0
        self.basicColor = BasicColorFactory.getInstance().BLACK
        if "color" not in vars(self): self.color = 0
        if "width" not in vars(self): self.width = 0
        if "height" not in vars(self): self.height = 0
        self.name = StringUtil.getInstance().EMPTY_STRING
        self.animationInterface = NullAnimationFactory.getFactoryInstance().getInstance(0)
        self.backgroundColor = int(BasicColorFactory.getInstance().GREY)
    

    def __init__(self):
        SelectionHudPaintable._java_defaults(self)
        from ab.org.allbinary.logic.math.PrimitiveLongUtil import PrimitiveLongUtil
        super(SelectionHudPaintable, self).__init__()
        SelectionHudPaintable._init_fields(self)
        self.update()
        self.primitiveLongUtil = PrimitiveLongUtil.createPowerOfTen(10000)
    

    @java_hints(graphics="Graphics")
    def updateMeasurement(self, graphics):
        from ab.javax.microedition.lcdui.Font import Font
        from ab.javax.microedition.lcdui.Graphics import Graphics
        from ab.org.allbinary.graphics.font.MyFontProcessor import MyFontProcessor
        from ab.org.allbinary.input.motion.button.CommonButtons import CommonButtons
        commonButtons = CommonButtons.getInstance()
        font = graphics.getFont()
        self.setHeight(commonButtons.STANDARD_BUTTON_SIZE + font.getHeight())
        self.myFontProcessor = MyFontProcessor.getInstance()
    

    def update(self):
        from ab.org.allbinary.graphics.displayable.DisplayInfoSingleton import DisplayInfoSingleton
        from ab.org.allbinary.input.motion.button.CommonButtons import CommonButtons
        from ab.org.allbinary.input.motion.button.TouchButtonLocationHelper import TouchButtonLocationHelper
        commonButtons = CommonButtons.getInstance()
        touchButtonLocationHelper = TouchButtonLocationHelper()
        displayInfoSingleton = DisplayInfoSingleton.getInstance()
        self.x = commonButtons.STANDARD_BUTTON_SIZE + touchButtonLocationHelper.getColumnsRemainderHalf()
        self.textX = (_jw if [_jw for _jw in (self.getX() + 4,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
        self.width = displayInfoSingleton.getLastWidth() - (_jw if [_jw for _jw in (self.getX() * 2,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
        self.imageX = self.getWidth() + touchButtonLocationHelper.getColumnsRemainderHalf() - 10
        self.myFontProcessor = self.updateMyFontProcessor
    

    def updateSelectionInfo(self):
        pass
    

    def updateInfo(self):
        pass
    

    def getPrimitiveLongUtil(self):
        from ab.org.allbinary.logic.math.PrimitiveLongUtil import PrimitiveLongUtil
        return self.primitiveLongUtil
    

    @java_hints(animationInterface="Animation")
    def setAnimationInterface(self, animationInterface):
        from ab.org.allbinary.animation.Animation import Animation
        self.animationInterface = animationInterface
    

    def getAnimationInterface(self):
        from ab.org.allbinary.animation.Animation import Animation
        return self.animationInterface
    

    @java_hints(name="str")
    def setName(self, name):
        self.name = name
    

    def getName(self):
        return self.name
    

    @java_hints(basicColor="BasicColor")
    def setBasicColorP(self, basicColor):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        self.basicColor = basicColor
        self.setColor(int(basicColor))
    

    def getBasicColorP(self):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        return self.basicColor
    

    @java_hints(color="int")
    def setColor(self, color):
        self.color = color
    

    def getColor(self):
        return self.color
    

    def getWidth(self):
        return self.width
    

    @java_hints(height="int")
    def setHeight(self, height):
        self.height = height
    

    def getHeight(self):
        return self.height
    

    def getX(self):
        return self.x
    

    @java_hints(graphics="Graphics")
    def paint(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        self.myFontProcessor.process(graphics)
        graphics.setColor(self.backgroundColor)
        graphics.drawRect(self.getX(), self.y, self.getWidth(), self.getHeight())
        graphics.setColor(self.getColor())
        graphics.drawString(self.getName(), self.textX, self.y, 0)
# from javax.microedition.lcdui.Font import Font
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.animation.Animation import Animation
# from org.allbinary.animation.NullAnimationFactory import NullAnimationFactory
# from org.allbinary.graphics.color.BasicColor import BasicColor
# from org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
# from org.allbinary.graphics.displayable.DisplayInfoSingleton import DisplayInfoSingleton
# from org.allbinary.graphics.font.MyFontProcessor import MyFontProcessor
# from org.allbinary.graphics.font.UpdateMyFontProcessor import UpdateMyFontProcessor
# from org.allbinary.input.motion.button.CommonButtons import CommonButtons
# from org.allbinary.input.motion.button.TouchButtonLocationHelper import TouchButtonLocationHelper
# from org.allbinary.logic.math.PrimitiveLongUtil import PrimitiveLongUtil


