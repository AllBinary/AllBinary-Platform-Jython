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
# package org.allbinary.game.layer

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.image.opengles.OpenGLSurfaceChangedInterface import OpenGLSurfaceChangedInterface
from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
from ab.org.allbinary.view.event.ViewPositionEventListenerInterface import ViewPositionEventListenerInterface


@java_inherited_overloads
class AllBinaryGameLayer(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(AllBinaryLayer, ViewPositionEventListenerInterface, OpenGLSurfaceChangedInterface))
    def _java_defaults(self):
        vars(self).setdefault("commonStrings", None)
        vars(self).setdefault("basicSetColorUtil", None)
        vars(self).setdefault("RED", None)
        vars(self).setdefault("paintable", None)
        vars(self).setdefault("gameKeyEventList", None)

    def _init_fields(self):
        from ab.org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
        from ab.org.allbinary.graphics.color.BasicColorSetUtil import BasicColorSetUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        self.commonStrings = CommonStrings.getInstance()
        self.basicSetColorUtil = BasicColorSetUtil.getInstance()
        self.RED = BasicColorFactory.getInstance().RED
        self.paintable = AllBinaryGameLayer.createPaintable()
        self.gameKeyEventList = BasicArrayListD()
    

    @staticmethod
    def createPaintable():
        from ab.org.allbinary.game.layer.SWTUtil import SWTUtil
        from ab.org.allbinary.game.layer.SWTBlackPaintable import SWTBlackPaintable
        from ab.org.allbinary.graphics.paint.NullPaintable import NullPaintable
        from ab.org.allbinary.graphics.paint.Paintable import Paintable
        if SWTUtil.isSWT:
            return SWTBlackPaintable()
        return NullPaintable.getInstance()
    

    def __init__(self, name, layerInfo, viewPosition):
        AllBinaryGameLayer._java_defaults(self)
        from ab.org.allbinary.graphics.Rectangle import Rectangle
        from ab.org.allbinary.view.ViewPositionBase import ViewPositionBase
        super(AllBinaryGameLayer, self).__init__(name, layerInfo, viewPosition)
        AllBinaryGameLayer._init_fields(self)
    

    # throws Exception
    def set(self, gl):
        from ab.javax.microedition.khronos.opengles.GL import GL
        raise Exception(self.commonStrings.NOT_IMPLEMENTED)
    

    def move(self):
        pass
    

    def getGameKeyEventList(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        return self.gameKeyEventList
    

    # throws Exception
    def processInput(self, allBinaryLayerManager):
        from ab.org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
        raise Exception(self.commonStrings.NOT_IMPLEMENTED)
    

    # throws Exception
    def processTick(self, allBinaryLayerManager):
        from ab.org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
        raise Exception(self.commonStrings.NOT_IMPLEMENTED)
    

    def onEvent(self, eventObject):
        from ab.org.allbinary.logic.communication.log.ForcedLogUtil import ForcedLogUtil
        from ab.org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
        from ab.org.allbinary.logic.util.event.EventStrings import EventStrings
        ForcedLogUtil.log(EventStrings.getInstance().PERFORMANCE_MESSAGE, self)
    

    # throws Exception
    def onViewPositionChangeEvent(self):
        self.onChangeEvent(self.viewPositionEvent)
    

    # throws Exception
    def onChangeEvent(self, layerManagerEvent):
        from ab.org.allbinary.game.layer.GameLayerUtil import GameLayerUtil
        from ab.org.allbinary.view.event.ViewPositionEvent import ViewPositionEvent
        if GameLayerUtil.isOnScreen(self):
            self.setVisible(True)
        else:
            self.setVisible(False)
    

    def paintFirst(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        self.paintable.paint(graphics)
    

    def paintDebug(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        from ab.org.allbinary.view.ViewPositionBase import ViewPositionBase
        viewPosition = self.getViewPosition()
        viewX = viewPosition.getX()
        viewY = viewPosition.getY()
        self.basicSetColorUtil.setBasicColorP(graphics, self.RED)
        graphics.drawRect(viewX, viewY, self.getWidth(), self.getHeight())
    

    def setWidth(self, width):
        java_super_call(super(AllBinaryGameLayer, self), "setLayerWidth", width)
        self.setHalfWidth(int(width) >> (int(1) & 31))
    

    def setHeight(self, height):
        java_super_call(super(AllBinaryGameLayer, self), "setLayerHeight", height)
        self.setHalfHeight(int(height) >> (int(1) & 31))
# from javax.microedition.khronos.opengles.GL import GL
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.graphics.Rectangle import Rectangle
# from org.allbinary.graphics.color.BasicColor import BasicColor
# from org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
# from org.allbinary.graphics.color.BasicColorSetUtil import BasicColorSetUtil
# from org.allbinary.graphics.paint.NullPaintable import NullPaintable
# from org.allbinary.graphics.paint.Paintable import Paintable
# from org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
# from org.allbinary.logic.communication.log.ForcedLogUtil import ForcedLogUtil
# from org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
# from org.allbinary.logic.util.event.EventStrings import EventStrings
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.view.ViewPositionBase import ViewPositionBase
# from org.allbinary.view.event.ViewPositionEvent import ViewPositionEvent


