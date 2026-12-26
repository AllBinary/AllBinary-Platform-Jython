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

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.animation.AnimationInterfaceFactoryInterface import AnimationInterfaceFactoryInterface


class CustomTextBoxIndexedAnimationFactory(AnimationInterfaceFactoryInterface):

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        if "scaleProperties" not in vars(self): self.scaleProperties = None
        if "maxLength" not in vars(self): self.maxLength = 0
    

    @java_hints(fontSize="int", maxLength="int")
    def __init__(self, fontSize, maxLength):
        from ab.org.allbinary.media.ScaleProperties import ScaleProperties
        CustomTextBoxIndexedAnimationFactory._init_fields(self)
        self.scaleProperties = ScaleProperties()
        self.scaleProperties.scaleHeight = fontSize
        self.maxLength = maxLength
    

    # throws Exception
    @java_hints(instanceId="int")
    def getInstance(self, instanceId):
        from ab.org.allbinary.animation.text.CustomTextBox2 import CustomTextBox2
        from ab.org.allbinary.animation.text.CustomTextBoxIndexedAnimation import CustomTextBoxIndexedAnimation
        from ab.javax.microedition.lcdui.Font import Font
        from ab.javax.microedition.lcdui.TextField import TextField
        from ab.org.allbinary.graphics.form.item.CustomTextBox import CustomTextBox
        from ab.org.allbinary.animation.Animation import Animation
        from ab.org.allbinary.game.canvas.ABToGBUtil import ABToGBUtil
        from ab.org.allbinary.game.displayable.canvas.AllBinaryGameCanvas import AllBinaryGameCanvas
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        abToGBUtil = ABToGBUtil.getInstance()
        abCanvas = abToGBUtil.abCanvas
        font = Font.getFont(Font.FACE_SYSTEM, Font.STYLE_PLAIN, self.scaleProperties.scaleHeight)
        customTextBox = CustomTextBox2(abCanvas.getCustomCommandListener(), StringUtil.getInstance().EMPTY_STRING, StringUtil.getInstance().EMPTY_STRING, self.maxLength, TextField.ANY, font, abCanvas.getLayerManager().getBackgroundBasicColor(), abCanvas.getLayerManager().getForegroundBasicColor())
        return CustomTextBoxIndexedAnimation(customTextBox)
    

    @java_hints(scaleProperties="ScaleProperties")
    def setInitialScale(self, scaleProperties):
        from ab.org.allbinary.media.ScaleProperties import ScaleProperties
        fontSize = self.scaleProperties.scaleHeight
        self.scaleProperties = scaleProperties
        if self.scaleProperties.scaleHeight < 6:
            self.scaleProperties.scaleHeight = fontSize
# from javax.microedition.lcdui.Font import Font
# from javax.microedition.lcdui.TextField import TextField
# from org.allbinary.graphics.form.item.CustomTextBox import CustomTextBox
# from org.allbinary.animation.Animation import Animation
# from org.allbinary.game.canvas.ABToGBUtil import ABToGBUtil
# from org.allbinary.game.displayable.canvas.AllBinaryGameCanvas import AllBinaryGameCanvas
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.media.ScaleProperties import ScaleProperties


