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
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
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
    

    @java_hints(partInterfaceArray="list[PartInterface]", dropSize="int", startIndex="int", countedTotalStringColor="int", countedPartsBorder="int")
    def __init__(self, partInterfaceArray, dropSize, startIndex, countedTotalStringColor, countedPartsBorder):
        CountedLayersHudPaintable._init_fields(self)
        self.partInterfaceArray = partInterfaceArray
        self.startIndex = startIndex
        self.countedTotalStringColor = countedTotalStringColor
        self.countedPartsBorder = countedPartsBorder
        self.dropSize = dropSize
    

    @java_hints(graphics="Graphics")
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
    

    @java_hints(graphics="Graphics")
    def paint(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        from ab.org.allbinary.game.layer.pickup.PickedUpLayerInterfaceFactoryInterface import PickedUpLayerInterfaceFactoryInterface
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        self.myFontProcessor.process(graphics)
        lastWidth = self.displayInfoSingleton.getLastWidth()
        widthEdge = (_jw if [_jw for _jw in (lastWidth - self.dropSize,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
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
                y = (_jw if [_jw for _jw in (40 + (count * self.height),)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
                layerInterface.setPosition(widthEdge, y, layerInterface.getZP())
                layerInterface.paint(graphics)
                graphics.setColor(self.countedTotalStringColor)
                countedLayerInterfaceFactory.paint(graphics)
                charArray = countedLayerInterfaceFactory.getTotalString()
                graphics.drawChars(charArray, 0, len(charArray), widthEdge - countedLayerInterfaceFactory.getXOffset(), y, 0)
                count = count + 1 if count != 2147483647 else -2147483648
        if count > 0:
            graphics.setColor(self.countedPartsBorder)
            graphics.drawRect((_jw if [_jw for _jw in (lastWidth - (CountedLayersHudPaintable.XXStringWidth + self.dropSize),)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), 40, (_jw if [_jw for _jw in (CountedLayersHudPaintable.XXStringWidth + self.dropSize,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), (_jw if [_jw for _jw in ((count * self.height) + 3,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
    

    @java_hints(graphics="Graphics")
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


