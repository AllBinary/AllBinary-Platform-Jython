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
# package org.allbinary.game.part

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.graphics.font.UpdateMyFontInterface import UpdateMyFontInterface
from ab.org.allbinary.graphics.paint.PaintableInterface import PaintableInterface


class CountedLayersHudPaintable(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(PaintableInterface, UpdateMyFontInterface))
    XXStringWidth = 0

    def _init_fields(self):
        from ab.org.allbinary.graphics.displayable.DisplayInfoSingleton import DisplayInfoSingleton
        from ab.org.allbinary.graphics.font.UpdateMyFontProcessor import UpdateMyFontProcessor
        self.displayInfoSingleton = DisplayInfoSingleton.getInstance()
        if "partInterfaceArray" not in vars(self): self.partInterfaceArray = None
        if "countedTotalStringColor" not in vars(self): self.countedTotalStringColor = 0
        if "countedPartsBorder" not in vars(self): self.countedPartsBorder = 0
        if "startIndex" not in vars(self): self.startIndex = 0
        if "dropSize" not in vars(self): self.dropSize = 0
        self.myFontProcessor = UpdateMyFontProcessor(self)
        if "height" not in vars(self): self.height = 0
    

    def __init__(self, partInterfaceArray, dropSize, startIndex, countedTotalStringColor, countedPartsBorder):
        CountedLayersHudPaintable._init_fields(self)
        self.partInterfaceArray = partInterfaceArray
        self.startIndex = startIndex
        self.countedTotalStringColor = countedTotalStringColor
        self.countedPartsBorder = countedPartsBorder
        self.dropSize = dropSize
    

    def updateMeasurement(self, graphics):
        from ab.javax.microedition.lcdui.Font import Font
        from ab.javax.microedition.lcdui.Graphics import Graphics
        from ab.org.allbinary.graphics.font.MyFontProcessor import MyFontProcessor
        font = graphics.getFont()
        self.height = font.getHeight()
        if self.dropSize > font.getHeight():
            self.height = self.dropSize
        if CountedLayersHudPaintable.XXStringWidth == 0:
            XXString = "XX"
            CountedLayersHudPaintable.XXStringWidth = font.stringWidth(XXString)
        self.myFontProcessor = MyFontProcessor.getInstance()
    

    def paint(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        from ab.org.allbinary.game.layer.pickup.PickedUpLayerInterfaceFactoryInterface import PickedUpLayerInterfaceFactoryInterface
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        self.myFontProcessor.process(graphics)
        lastWidth = self.displayInfoSingleton.getLastWidth()
        widthEdge = lastWidth - self.dropSize
        size = len(self.partInterfaceArray)
        count = 0
        y = 0
        countedLayerInterfaceFactory = None
        pickedUpLayerInterfaceFactoryInterface = None
        layerInterface = None
        charArray = None
        for index in range(self.startIndex, size):
            countedLayerInterfaceFactory = self.partInterfaceArray[index]
            if countedLayerInterfaceFactory.getTotal() > 0:
                pickedUpLayerInterfaceFactoryInterface = countedLayerInterfaceFactory.getCountedPickedUpLayerInterfaceFactory()
                layerInterface = pickedUpLayerInterfaceFactoryInterface.getIconLayer()
                y = 40 + (count * self.height)
                layerInterface.setPosition(widthEdge, y, layerInterface.getZP())
                layerInterface.paint(graphics)
                graphics.setColor(self.countedTotalStringColor)
                countedLayerInterfaceFactory.paint(graphics)
                charArray = countedLayerInterfaceFactory.getTotalString()
                graphics.drawChars(charArray, 0, len(charArray), widthEdge - countedLayerInterfaceFactory.getXOffset(), y, 0)
                count += 1
        if count > 0:
            graphics.setColor(self.countedPartsBorder)
            graphics.drawRect(lastWidth - (CountedLayersHudPaintable.XXStringWidth + self.dropSize), 40, CountedLayersHudPaintable.XXStringWidth + self.dropSize, (count * self.height) + 3)
    

    def paintThreed(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        pass
# from javax.microedition.lcdui.Font import Font
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.game.layer.pickup.PickedUpLayerInterfaceFactoryInterface import PickedUpLayerInterfaceFactoryInterface
# from org.allbinary.graphics.displayable.DisplayInfoSingleton import DisplayInfoSingleton
# from org.allbinary.graphics.font.MyFontProcessor import MyFontProcessor
# from org.allbinary.graphics.font.UpdateMyFontProcessor import UpdateMyFontProcessor
# from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer


