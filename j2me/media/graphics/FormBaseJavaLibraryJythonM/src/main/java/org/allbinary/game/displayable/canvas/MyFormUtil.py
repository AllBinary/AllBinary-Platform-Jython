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
# package org.allbinary.game.displayable.canvas

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class MyFormUtil(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.graphics.RectangleFactory import RectangleFactory
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        self.popupMenuRectangle = RectangleFactory.SINGLETON

    def __init__(self):
        MyFormUtil._init_fields(self)
    

    @staticmethod
    def getInstance():
        return MyFormUtil.instance
    

    @java_hints(graphics="Graphics")
    def updateMeasurement(self, graphics):
        from ab.javax.microedition.lcdui.Font import Font
        from ab.javax.microedition.lcdui.Graphics import Graphics
        from ab.org.allbinary.game.configuration.feature.Features import Features
        from ab.org.allbinary.graphics.PointFactory import PointFactory
        from ab.org.allbinary.graphics.Rectangle import Rectangle
        from ab.org.allbinary.graphics.displayable.DisplayInfoSingleton import DisplayInfoSingleton
        from ab.org.allbinary.graphics.font.MyFontProcessor import MyFontProcessor
        from ab.org.allbinary.graphics.opengles.OpenGLFeatureFactory import OpenGLFeatureFactory
        from ab.org.allbinary.graphics.threed.SWTJOGLProcessor import SWTJOGLProcessor
        font = graphics.getFont()
        displayInfo = DisplayInfoSingleton.getInstance()
        features = Features.getInstance()
        isOpenGL = features.isDefault(OpenGLFeatureFactory.getInstance().OPENGL)
        TOTAL_CHAR_WIDTH = (2 if (java_predicate(SWTJOGLProcessor.getInstance(), "isJOGL") and isOpenGL) or java_predicate(MyFontProcessor.getInstance(), "isFontLoaded") else 3)
        width = MyFontProcessor.defaultStringWidth(font, TOTAL_CHAR_WIDTH)
        pointFactory = PointFactory.getInstance()
        if displayInfo.getLastHeight() < 320:
            self.popupMenuRectangle = Rectangle(pointFactory.createXY(0, 25), width, (font.getHeight() * 4) + 2)
        else:
            self.popupMenuRectangle = Rectangle(pointFactory.createXY(0, displayInfo.getLastHalfHeight() - 70), width, (font.getHeight() * 5))
    

    def getPopupMenuRectangle(self):
        from ab.org.allbinary.graphics.Rectangle import Rectangle
        return self.popupMenuRectangle
# from javax.microedition.lcdui.Font import Font
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.game.configuration.feature.Features import Features
# from org.allbinary.graphics.PointFactory import PointFactory
# from org.allbinary.graphics.Rectangle import Rectangle
# from org.allbinary.graphics.RectangleFactory import RectangleFactory
# from org.allbinary.graphics.displayable.DisplayInfoSingleton import DisplayInfoSingleton
# from org.allbinary.graphics.font.MyFontProcessor import MyFontProcessor
# from org.allbinary.graphics.opengles.OpenGLFeatureFactory import OpenGLFeatureFactory
# from org.allbinary.graphics.threed.SWTJOGLProcessor import SWTJOGLProcessor
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.string.CommonStrings import CommonStrings


def _MyFormUtil_instance():
    return MyFormUtil()

lazy_static(MyFormUtil, "instance", _MyFormUtil_instance)

