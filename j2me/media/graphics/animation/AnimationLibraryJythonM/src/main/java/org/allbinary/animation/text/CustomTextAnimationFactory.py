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

from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.animation.AnimationInterfaceFactoryInterface import AnimationInterfaceFactoryInterface


class CustomTextAnimationFactory(AnimationInterfaceFactoryInterface):

    def _init_fields(self):
        from ab.org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        if "animationBehaviorFactory" not in vars(self): self.animationBehaviorFactory = None
        self.basicColor = BasicColorFactory.getInstance().BLACK
        if "text" not in vars(self): self.text = None
        if "initScaleHeight" not in vars(self): self.initScaleHeight = 0
        self.dx = 0
        self.dy = 0
        if "font" not in vars(self): self.font = None
        if "scaleProperties" not in vars(self): self.scaleProperties = None
    

    @staticmethod
    @java_hints(text="str", fontSize="int", dx="int", dy="int", animationBehaviorFactory="AnimationBehaviorFactory")
    def createDXY(text, fontSize, dx, dy, animationBehaviorFactory):
        from ab.org.allbinary.animation.AnimationBehaviorFactory import AnimationBehaviorFactory
        customTextAnimationFactory = CustomTextAnimationFactory(text, fontSize, animationBehaviorFactory)
        customTextAnimationFactory.dx = dx
        customTextAnimationFactory.dy = dy
        return customTextAnimationFactory
    

    @java_hints(text="str", fontSize="int", animationBehaviorFactory="AnimationBehaviorFactory")
    def __init__(self, text, fontSize, animationBehaviorFactory):
        from ab.javax.microedition.lcdui.Font import Font
        from ab.org.allbinary.animation.AnimationBehaviorFactory import AnimationBehaviorFactory
        from ab.org.allbinary.media.ScaleProperties import ScaleProperties
        CustomTextAnimationFactory._init_fields(self)
        self.scaleProperties = ScaleProperties()
        self.text = text
        self.scaleProperties.scaleHeight = (_jw if [_jw for _jw in (fontSize - (java_idiv(fontSize, 4)),)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
        self.initScaleHeight = self.scaleProperties.scaleHeight
        self.animationBehaviorFactory = animationBehaviorFactory
        self.font = Font.getFont(Font.FACE_SYSTEM, Font.STYLE_PLAIN, self.initScaleHeight)
    

    # throws Exception
    @java_hints(instanceId="int")
    def getInstance(self, instanceId):
        from ab.org.allbinary.animation.text.CustomTextAnimation import CustomTextAnimation
        from ab.org.allbinary.animation.text.AdjustCustomTextAnimation import AdjustCustomTextAnimation
        from ab.org.allbinary.animation.Animation import Animation
        customTextAnimation = None
        if self.dx != 0 or self.dy != 0:
            customTextAnimation = AdjustCustomTextAnimation(self.text, self.scaleProperties.scaleHeight, self.dx, self.dy, self.animationBehaviorFactory.getOrCreateInstance())
        else:
            customTextAnimation = CustomTextAnimation(self.text, self.scaleProperties.scaleHeight, self.animationBehaviorFactory.getOrCreateInstance())
        customTextAnimation.setBasicColorP(self.basicColor)
        return customTextAnimation
    

    @java_hints(scaleProperties="ScaleProperties")
    def setInitialScale(self, scaleProperties):
        from ab.org.allbinary.media.ScaleProperties import ScaleProperties
        pass
    

    def getWidth(self):
        return self.font.stringWidth(self.text)
    

    def getHeight(self):
        return self.font.getHeight()
# from javax.microedition.lcdui.Font import Font
# from org.allbinary.animation.Animation import Animation
# from org.allbinary.animation.AnimationBehaviorFactory import AnimationBehaviorFactory
# from org.allbinary.graphics.color.BasicColor import BasicColor
# from org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.media.ScaleProperties import ScaleProperties


