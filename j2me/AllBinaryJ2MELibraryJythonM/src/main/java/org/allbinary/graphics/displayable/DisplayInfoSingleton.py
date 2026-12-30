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
# package org.allbinary.graphics.displayable

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import lazy_static


class DisplayInfoSingleton(object):
    SINGLETON = None

    def _init_fields(self):
        from ab.org.allbinary.graphics.displayable.event.DisplayChangeEvent import DisplayChangeEvent
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonLabels import CommonLabels
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        self.logUtil = LogUtil.getInstance()
        self.commonLabels = CommonLabels.getInstance()
        self.commonSeps = CommonSeps.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        self.ORIENTATION = "ORIENTATION"
        self.ADJUSTING_FOR_SCALING_IN_PORTRAIT = "Adjusting for Scaling in portrait display ratio: "
        self.ADJUSTING_FOR_SCALING_IN_LANDSCAPE = "Adjusting for Scaling in landscape display ratio: "
        self.last = [0] * (4)
        self.lastHalf = [0] * (4)
        self.full = [0] * (4)
        if "top" not in vars(self): self.top = 0
        if "left" not in vars(self): self.left = 0
        if "xOffset" not in vars(self): self.xOffset = 0
        if "yOffset" not in vars(self): self.yOffset = 0
        if "scaleLargestTo" not in vars(self): self.scaleLargestTo = 0.0
        self.WIDTH = 0
        self.HEIGHT = 1
        self.CUSTOM_WIDTH = 2
        self.CUSTOM_HEIGHT = 3
        self.scalableListener = BaseScalable()
        if "displayRatio" not in vars(self): self.displayRatio = 0.0
        self.ratio = 1.0
        self.SET_LAST_SIZE_METHOD_NAME = "setLastSize"
        self.FULL_WIDTH = " FullWidth: "
        self.FULL_HEIGHT = " FullHeight: "
        self.LAST_WIDTH = "LastWidth: "
        self.LAST_HEIGHT = " LastHeight: "
        self.PORTRAIT = "Portrait"
        self.LANDSCAPE = "Landscape"
        self.displayChangeEvent = DisplayChangeEvent(self)
        self.FIRE_METHOD_NAME = "fire"
        self.REASON = "reason: "
        self.UPDATE_FROM_ORIENTATION_CHANGE = "Updating from Orientation Change "
        self.list_ = BasicArrayListD()
        self.DISPLAY_INFO = "Display Info: "
        self.FULL = "full"
        self.LAST = "last"
        self.LAST_HALF = "lastHalf"
    

    @staticmethod
    def getInstance():
        return DisplayInfoSingleton.SINGLETON
    

    def __init__(self):
        from ab.org.allbinary.AndroidUtil import AndroidUtil
        DisplayInfoSingleton._init_fields(self)
        size = len(self.last)
        for index in range(0, size):
            self.last[index] = 0
            self.lastHalf[index] = 0
            self.full[index] = 0
        if java_predicate(AndroidUtil, "isAndroid"):
            self.scaleLargestTo = 640.0
        else:
            self.scaleLargestTo = 1080.0
    

    def getLastHalf(self):
        return self.lastHalf
    

    def getLast(self):
        return self.last
    

    def getFull(self):
        return self.full
    

    def getScaleLargestTo(self):
        return self.scaleLargestTo
    

    @java_hints(scaleLargestTo="int")
    def setScaleLargestTo(self, scaleLargestTo):
        self.scaleLargestTo = float(scaleLargestTo)
    

    @java_hints(aLastWidth="int", aLastHeight="int", reason="str")
    def setLastSize(self, aLastWidth, aLastHeight, reason):
        if self.full[self.WIDTH] != aLastWidth or self.full[self.HEIGHT] != aLastHeight:
            self.setLastSizeForce(aLastWidth, aLastHeight, reason)
    

    @java_hints(aLastWidth="int", aLastHeight="int", reason="str")
    def setLastSizeForce(self, aLastWidth, aLastHeight, reason):
        from ab.org.allbinary.graphics.threed.SWTJOGLProcessor import SWTJOGLProcessor
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.system.os.GenericOperatingSystem import GenericOperatingSystem
        from ab.org.allbinary.logic.system.os.OperatingSystemFactory import OperatingSystemFactory
        from ab.org.allbinary.string.CommonLabels import CommonLabels
        stringMaker = StringMaker()
        self.logUtil.putF(unicode(stringMaker.append(CommonLabels.getInstance().START_LABEL).append(reason)), self, self.SET_LAST_SIZE_METHOD_NAME)
        aFullWidth = aLastWidth
        aFullHeight = aLastHeight
        stringMaker.delete(0, stringMaker.length())
        self.logUtil.putF(unicode(stringMaker.append(self.FULL_WIDTH).appendint(aFullWidth).append(self.FULL_HEIGHT).appendint(aFullHeight).append(unicode(self))), self, self.SET_LAST_SIZE_METHOD_NAME)
        operatingSystemInterface = OperatingSystemFactory.getInstance().getOperatingSystemInstance()
        if java_predicate(operatingSystemInterface, "isOverScan"):
            aLastWidth = java_divide(aLastWidth * operatingSystemInterface.getOverScanXPercent(), 100)
            aLastHeight = java_divide(aLastHeight * operatingSystemInterface.getOverScanYPercent(), 100)
        if java_predicate(operatingSystemInterface, "isScalable"):
            if self.isPortraitWH(aLastWidth, aLastHeight):
                if float(aLastHeight) > self.scaleLargestTo:
                    self.displayRatio = (self.scaleLargestTo / float(aLastHeight) if float(aLastHeight) else java_fdiv(self.scaleLargestTo, float(aLastHeight)))
                    self.ratio = (float(aLastHeight) / self.scaleLargestTo if self.scaleLargestTo else java_fdiv(float(aLastHeight), self.scaleLargestTo))
                    stringMaker.delete(0, stringMaker.length())
                    self.logUtil.putF(unicode(stringMaker.append(self.ADJUSTING_FOR_SCALING_IN_PORTRAIT).appendfloat(self.displayRatio)), self, self.SET_LAST_SIZE_METHOD_NAME)
                    aLastWidth = java_d2i((float(aLastWidth) * self.displayRatio))
                    aLastHeight = java_d2i((float(aLastHeight) * self.displayRatio))
                    self.scalableListener.scale(self.ratio)
                else:
                    self.ratio = 1.0
                    self.scalableListener.scale(self.ratio)
            else:
                if float(aLastWidth) > self.scaleLargestTo:
                    self.displayRatio = (self.scaleLargestTo / float(aLastWidth) if float(aLastWidth) else java_fdiv(self.scaleLargestTo, float(aLastWidth)))
                    self.ratio = (float(aLastWidth) / self.scaleLargestTo if self.scaleLargestTo else java_fdiv(float(aLastWidth), self.scaleLargestTo))
                    stringMaker.delete(0, stringMaker.length())
                    self.logUtil.putF(unicode(stringMaker.append(self.ADJUSTING_FOR_SCALING_IN_LANDSCAPE).appendfloat(self.displayRatio)), self, self.SET_LAST_SIZE_METHOD_NAME)
                    aLastWidth = java_d2i((float(aLastWidth) * self.displayRatio))
                    aLastHeight = java_d2i((float(aLastHeight) * self.displayRatio))
                    self.scalableListener.scale(self.ratio)
                else:
                    self.ratio = 1.0
                    self.scalableListener.scale(self.ratio)
        stringMaker.delete(0, stringMaker.length())
        self.logUtil.putF(unicode(stringMaker.append(self.LAST_WIDTH).appendint(aLastWidth).append(self.LAST_HEIGHT).appendint(aLastHeight)), self, self.SET_LAST_SIZE_METHOD_NAME)
        self.xOffset = (_jw if [_jw for _jw in (aFullWidth - aLastWidth,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
        self.yOffset = (_jw if [_jw for _jw in (aFullHeight - aLastHeight,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
        self.left = self.scalableListener.getLeft(self.xOffset)
        self.top = self.scalableListener.getTop(self.yOffset)
        self.full[self.WIDTH] = aFullWidth
        self.full[self.HEIGHT] = aFullHeight
        self.last[self.WIDTH] = aLastWidth
        self.lastHalf[self.WIDTH] = (int(self.last[self.WIDTH]) >> (int(1) & 31))
        self.last[self.HEIGHT] = aLastHeight
        self.lastHalf[self.HEIGHT] = (int(self.last[self.HEIGHT]) >> (int(1) & 31))
        SWTJOGLProcessor.getInstance().setCustom(aLastWidth, aLastHeight, self.ratio)
        self.add(self.SET_LAST_SIZE_METHOD_NAME)
    

    @java_hints(lastWidth="int", lastHeight="int")
    def isPortraitWH(self, lastWidth, lastHeight):
        if lastHeight > lastWidth:
            return True
        else:
            return False
    

    def isPortrait(self):
        return self.isPortraitWH(self.last[self.WIDTH], self.last[self.HEIGHT])
    

    @java_hints(reason="str")
    def add(self, reason):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        stringMaker = StringMaker()
        self.logUtil.putF(unicode(stringMaker.append(self.REASON).append(reason)), self, self.FIRE_METHOD_NAME)
        stringMaker.delete(0, stringMaker.length())
        self.logUtil.putF(self.toStringAppend(stringMaker), self, self.FIRE_METHOD_NAME)
        self.list_.add(reason)
    

    def process(self):
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        try:
            if self.list_.size() > 0:
                self.processForced()
            self.list_.clear()
        except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
            PreLogUtil.putOE(self.commonStrings.EXCEPTION, self, self.FIRE_METHOD_NAME, e)
    

    def processForced(self):
        from ab.org.allbinary.graphics.displayable.event.DisplayChangeEventHandler import DisplayChangeEventHandler
        from ab.org.allbinary.graphics.displayable.event.LastDisplayChangeEventHandler import LastDisplayChangeEventHandler
        from ab.org.allbinary.graphics.threed.SWTJOGLProcessor import SWTJOGLProcessor
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        try:
            swtJOGLProcessor = SWTJOGLProcessor.getInstance()
            swtJOGLProcessor.clear()
            DisplayChangeEventHandler.getInstance().fireEvent(self.displayChangeEvent)
            LastDisplayChangeEventHandler.getInstance().fireEvent(self.displayChangeEvent)
            swtJOGLProcessor.onSurfaceChanged()
        except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
            PreLogUtil.putOE(self.commonStrings.EXCEPTION, self, self.FIRE_METHOD_NAME, e)
    

    @java_hints(displayable="Displayable", reason="str")
    def update(self, displayable, reason):
        from ab.javax.microedition.lcdui.Displayable import Displayable
        from ab.org.allbinary.game.configuration.feature.Features import Features
        from ab.org.allbinary.graphics.opengles.OpenGLFeatureFactory import OpenGLFeatureFactory
        from ab.org.allbinary.graphics.threed.SWTJOGLProcessor import SWTJOGLProcessor
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.system.os.GenericOperatingSystem import GenericOperatingSystem
        from ab.org.allbinary.logic.system.os.OperatingSystemFactory import OperatingSystemFactory
        from ab.org.allbinary.string.CommonLabels import CommonLabels
        aLastWidth = displayable.getWidth()
        aLastHeight = displayable.getHeight()
        aFullWidth = aLastWidth
        aFullHeight = aLastHeight
        stringMaker = StringMaker()
        self.logUtil.putF(unicode(stringMaker.append(CommonLabels.getInstance().START_LABEL).append(reason).append(self.LAST_WIDTH).appendint(aLastWidth).append(self.LAST_HEIGHT).appendint(aLastHeight).append(self.commonSeps.SPACE).append(unicode(self))), self, self.commonStrings.UPDATE)
        if aLastWidth > 0 and aLastHeight > 0:
            features = Features.getInstance()
            openGLFeatureFactory = OpenGLFeatureFactory.getInstance()
            if not (features.isDefault(openGLFeatureFactory.OPENGL)) or self.last[self.WIDTH] != aLastWidth or self.last[self.HEIGHT] != aLastHeight:
                stringMaker.delete(0, stringMaker.length())
                self.logUtil.putF(unicode(stringMaker.append(self.UPDATE_FROM_ORIENTATION_CHANGE)), self, self.commonStrings.UPDATE)
                operatingSystemInterface = OperatingSystemFactory.getInstance().getOperatingSystemInstance()
                if java_predicate(operatingSystemInterface, "isOverScan"):
                    aLastWidth = java_divide(aLastWidth * operatingSystemInterface.getOverScanXPercent(), 100)
                    aLastHeight = java_divide(aLastHeight * operatingSystemInterface.getOverScanYPercent(), 100)
                if java_predicate(operatingSystemInterface, "isScalable"):
                    if self.isPortraitWH(aLastWidth, aLastHeight):
                        if float(aLastHeight) > self.scaleLargestTo:
                            self.displayRatio = (self.scaleLargestTo / float(aLastHeight) if float(aLastHeight) else java_fdiv(self.scaleLargestTo, float(aLastHeight)))
                            self.ratio = (float(aLastHeight) / self.scaleLargestTo if self.scaleLargestTo else java_fdiv(float(aLastHeight), self.scaleLargestTo))
                            stringMaker.delete(0, stringMaker.length())
                            self.logUtil.putF(unicode(stringMaker.append(self.ADJUSTING_FOR_SCALING_IN_PORTRAIT).appendfloat(self.displayRatio)), self, self.commonStrings.UPDATE)
                            aLastWidth = java_d2i((float(aLastWidth) * self.displayRatio))
                            aLastHeight = java_d2i((float(aLastHeight) * self.displayRatio))
                            self.scalableListener.scale(self.ratio)
                        else:
                            self.ratio = 1.0
                            self.scalableListener.scale(self.ratio)
                    else:
                        if float(aLastWidth) > self.scaleLargestTo:
                            self.displayRatio = (self.scaleLargestTo / float(aLastWidth) if float(aLastWidth) else java_fdiv(self.scaleLargestTo, float(aLastWidth)))
                            self.ratio = (float(aLastWidth) / self.scaleLargestTo if self.scaleLargestTo else java_fdiv(float(aLastWidth), self.scaleLargestTo))
                            stringMaker.delete(0, stringMaker.length())
                            self.logUtil.putF(unicode(stringMaker.append(self.ADJUSTING_FOR_SCALING_IN_LANDSCAPE).appendfloat(self.displayRatio)), self, self.commonStrings.UPDATE)
                            aLastWidth = java_d2i((float(aLastWidth) * self.displayRatio))
                            aLastHeight = java_d2i((float(aLastHeight) * self.displayRatio))
                            self.scalableListener.scale(self.ratio)
                        else:
                            self.ratio = 1.0
                            self.scalableListener.scale(self.ratio)
                stringMaker.delete(0, stringMaker.length())
                self.logUtil.putF(unicode(stringMaker.append(self.UPDATE_FROM_ORIENTATION_CHANGE).append(self.LAST_WIDTH).appendint(aLastWidth).append(self.LAST_HEIGHT).appendint(aLastHeight)), self, self.commonStrings.UPDATE)
                self.xOffset = (_jw if [_jw for _jw in (aFullWidth - aLastWidth,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
                self.yOffset = (_jw if [_jw for _jw in (aFullHeight - aLastHeight,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
                self.left = self.scalableListener.getLeft(self.xOffset)
                self.top = self.scalableListener.getTop(self.yOffset)
                self.full[self.WIDTH] = aFullWidth
                self.full[self.HEIGHT] = aFullHeight
                self.last[self.WIDTH] = aLastWidth
                self.lastHalf[self.WIDTH] = (int(self.last[self.WIDTH]) >> (int(1) & 31))
                self.last[self.HEIGHT] = aLastHeight
                self.lastHalf[self.HEIGHT] = (int(self.last[self.HEIGHT]) >> (int(1) & 31))
                SWTJOGLProcessor.getInstance().setCustom(aLastWidth, aLastHeight, self.ratio)
                self.add(self.commonStrings.UPDATE)
    

    def toString(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        stringBuffer = StringMaker()
        return self.toStringAppend(stringBuffer)

    def __str__(self):
        return self.toString()
    

    @java_hints(stringBuffer="StringMaker")
    def toStringAppend(self, stringBuffer):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        stringBuffer.append(self.DISPLAY_INFO)
        stringBuffer.append(self.FULL)
        stringBuffer.append(self.commonLabels.WIDTH_LABEL)
        stringBuffer.appendint(self.full[self.WIDTH])
        stringBuffer.append(self.commonSeps.SPACE)
        stringBuffer.append(self.FULL)
        stringBuffer.append(self.commonLabels.HEIGHT_LABEL)
        stringBuffer.appendint(self.full[self.HEIGHT])
        stringBuffer.append(self.commonSeps.SPACE)
        stringBuffer.append(self.LAST)
        stringBuffer.append(self.commonLabels.WIDTH_LABEL)
        stringBuffer.appendint(self.last[self.WIDTH])
        stringBuffer.append(self.commonSeps.SPACE)
        stringBuffer.append(self.LAST)
        stringBuffer.append(self.commonLabels.HEIGHT_LABEL)
        stringBuffer.appendint(self.last[self.HEIGHT])
        stringBuffer.append(self.commonSeps.SPACE)
        stringBuffer.append(self.LAST_HALF)
        stringBuffer.append(self.commonLabels.WIDTH_LABEL)
        stringBuffer.appendint(self.lastHalf[self.WIDTH])
        stringBuffer.append(self.commonSeps.SPACE)
        stringBuffer.append(self.LAST_HALF)
        stringBuffer.append(self.commonLabels.HEIGHT_LABEL)
        stringBuffer.appendint(self.lastHalf[self.HEIGHT])
        stringBuffer.append(self.commonSeps.SPACE)
        stringBuffer.append((self.PORTRAIT if java_predicate(self, "isPortrait") else self.LANDSCAPE))
        return unicode(stringBuffer)
    

    def getTop(self):
        return self.top
    

    def getLeft(self):
        return self.left
    

    def getLastWidth(self):
        return self.last[self.WIDTH]
    

    def getLastHeight(self):
        return self.last[self.HEIGHT]
    

    def getLastHalfWidth(self):
        return self.lastHalf[self.WIDTH]
    

    def getLastHalfHeight(self):
        return self.lastHalf[self.HEIGHT]
    

    def getCustomLastWidth(self):
        return self.last[self.CUSTOM_WIDTH]
    

    def getCustomLastHeight(self):
        return self.last[self.CUSTOM_HEIGHT]
    

    def getRawLastWidth(self):
        return self.last[self.WIDTH]
    

    def getRawLastHeight(self):
        return self.last[self.HEIGHT]
    

    @java_hints(width="int", height="int")
    def setCustom(self, width, height):
        self.last[self.CUSTOM_WIDTH] = width
        self.lastHalf[self.CUSTOM_WIDTH] = (int(self.last[self.CUSTOM_WIDTH]) >> (int(1) & 31))
        self.last[self.CUSTOM_HEIGHT] = height
        self.lastHalf[self.CUSTOM_HEIGHT] = (int(self.last[self.CUSTOM_HEIGHT]) >> (int(1) & 31))
    

    @java_hints(scalableListener="BaseScalable")
    def setScalableListener(self, scalableListener):
        self.scalableListener = scalableListener
    

    def getScalableListener(self):
        return self.scalableListener
    

    def getRatio(self):
        return self.ratio
    

    def getDisplayRatio(self):
        return self.displayRatio
    

    @java_hints(left="int", top="int")
    def setOffset(self, left, top):
        self.left = left
    

    def getxOffset(self):
        return self.xOffset
    

    def getyOffset(self):
        return self.yOffset
# from javax.microedition.lcdui.Displayable import Displayable
# from org.allbinary.AndroidUtil import AndroidUtil
# from org.allbinary.game.configuration.feature.Features import Features
# from org.allbinary.graphics.displayable.event.DisplayChangeEvent import DisplayChangeEvent
# from org.allbinary.graphics.displayable.event.DisplayChangeEventHandler import DisplayChangeEventHandler
# from org.allbinary.graphics.displayable.event.LastDisplayChangeEventHandler import LastDisplayChangeEventHandler
# from org.allbinary.graphics.opengles.OpenGLFeatureFactory import OpenGLFeatureFactory
# from org.allbinary.graphics.threed.SWTJOGLProcessor import SWTJOGLProcessor
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.system.os.GenericOperatingSystem import GenericOperatingSystem
# from org.allbinary.logic.system.os.OperatingSystemFactory import OperatingSystemFactory
# from org.allbinary.string.CommonLabels import CommonLabels
# from org.allbinary.string.CommonSeps import CommonSeps
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
from ab.org.allbinary.graphics.displayable.BaseScalable import BaseScalable


def _DisplayInfoSingleton_SINGLETON():
    return DisplayInfoSingleton()

lazy_static(DisplayInfoSingleton, "SINGLETON", _DisplayInfoSingleton_SINGLETON)

