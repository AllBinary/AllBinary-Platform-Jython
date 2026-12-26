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
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.graphics.font.UpdateMyFontInterface import UpdateMyFontInterface
from ab.org.allbinary.game.part.PartInterface import PartInterface


class CountedLayerInterfaceFactoryPart(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(PartInterface, UpdateMyFontInterface))
    NULL_COUNTED_LAYER_INTERFACE_FACTORY = None

    def _init_fields(self):
        from ab.org.allbinary.animation.NullAnimationFactory import NullAnimationFactory
        from ab.org.allbinary.game.layer.pickup.CountedPickedUpLayerInterfaceFactory import CountedPickedUpLayerInterfaceFactory
        from ab.org.allbinary.graphics.font.UpdateMyFontProcessor import UpdateMyFontProcessor
        from ab.org.allbinary.logic.NullUtil import NullUtil
        self.updateMyFontProcessor = UpdateMyFontProcessor(self)
        self.myFontProcessor = self.updateMyFontProcessor
        self.animationInterface = NullAnimationFactory.getFactoryInstance().getInstance(0)
        if "total" not in vars(self): self.total = 0
        self.totalString = NullUtil.getInstance().NULL_CHAR_ARRAY
        if "xOffset" not in vars(self): self.xOffset = 0
        self.countedPickedUpLayerInterfaceFactory = CountedPickedUpLayerInterfaceFactory.NULL_COUNTED_PICKUP_LAYER_FACTORY
        if "primitiveLongUtil" not in vars(self): self.primitiveLongUtil = None
    

    @java_hints(total="int", countedPickedUpLayerInterfaceFactory="CountedPickedUpLayerInterfaceFactory")
    def __init__(self, total, countedPickedUpLayerInterfaceFactory):
        from ab.org.allbinary.game.layer.pickup.CountedPickedUpLayerInterfaceFactory import CountedPickedUpLayerInterfaceFactory
        from ab.org.allbinary.logic.math.PrimitiveLongUtil import PrimitiveLongUtil
        CountedLayerInterfaceFactoryPart._init_fields(self)
        self.primitiveLongUtil = PrimitiveLongUtil.createPowerOfTen(1000)
        self.init(total, countedPickedUpLayerInterfaceFactory)
    

    @java_hints(graphics="Graphics")
    def updateMeasurement(self, graphics):
        from ab.javax.microedition.lcdui.Font import Font
        from ab.javax.microedition.lcdui.Graphics import Graphics
        from ab.org.allbinary.graphics.font.MyFontProcessor import MyFontProcessor
        font = graphics.getFont()
        self.setXOffset(font.charsWidth(self.totalString, 0, self.primitiveLongUtil.getCurrentTotalDigits()) + (font.getSize() >> 1))
        self.myFontProcessor = MyFontProcessor.getInstance()
    

    @java_hints(total="int", countedPickedUpLayerInterfaceFactory="CountedPickedUpLayerInterfaceFactory")
    def init(self, total, countedPickedUpLayerInterfaceFactory):
        from ab.org.allbinary.game.layer.pickup.CountedPickedUpLayerInterfaceFactory import CountedPickedUpLayerInterfaceFactory
        self.setCountedPickedUpLayerInterfaceFactory(countedPickedUpLayerInterfaceFactory)
        self.total = total
    

    # throws Exception
    @java_hints(hashtable="ABHashtable[object, object]", x="int", y="int", z="int")
    def getInstance(self, hashtable, x, y, z):
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        from ab.org.allbinary.util.ABHashtable import ABHashtable
        if self.total > 0:
            self.setTotal((_jw if [_jw for _jw in (self.total - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
            return self.getCountedPickedUpLayerInterfaceFactory().getNextInstance(hashtable, x, y, z)
        else:
            raise Exception("No more left. Could use a listener to automatically remove")
    

    def getTotal(self):
        return self.total
    

    @java_hints(total="int")
    def setTotal(self, total):
        self.total = total
        self.totalString = self.primitiveLongUtil.getCharArray(total)
        self.myFontProcessor = self.updateMyFontProcessor
    

    @java_hints(graphics="Graphics")
    def paint(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        self.myFontProcessor.process(graphics)
    

    @java_hints(graphics="Graphics")
    def paintThreed(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        pass
    

    def getAnimationInterface(self):
        from ab.org.allbinary.animation.Animation import Animation
        return self.animationInterface
    

    @java_hints(animationInterface="Animation")
    def setAnimationInterface(self, animationInterface):
        from ab.org.allbinary.animation.Animation import Animation
        self.animationInterface = animationInterface
    

    def getXOffset(self):
        return self.xOffset
    

    @java_hints(totalStringWidth="int")
    def setXOffset(self, totalStringWidth):
        self.xOffset = totalStringWidth
    

    def getTotalString(self):
        return self.totalString
    

    def getCountedPickedUpLayerInterfaceFactory(self):
        from ab.org.allbinary.game.layer.pickup.CountedPickedUpLayerInterfaceFactory import CountedPickedUpLayerInterfaceFactory
        return self.countedPickedUpLayerInterfaceFactory
    

    @java_hints(countedPickedUpLayerInterfaceFactory="CountedPickedUpLayerInterfaceFactory")
    def setCountedPickedUpLayerInterfaceFactory(self, countedPickedUpLayerInterfaceFactory):
        from ab.org.allbinary.game.layer.pickup.CountedPickedUpLayerInterfaceFactory import CountedPickedUpLayerInterfaceFactory
        self.countedPickedUpLayerInterfaceFactory = countedPickedUpLayerInterfaceFactory
# from javax.microedition.lcdui.Font import Font
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.animation.Animation import Animation
# from org.allbinary.animation.NullAnimationFactory import NullAnimationFactory
# from org.allbinary.game.layer.pickup.CountedPickedUpLayerInterfaceFactory import CountedPickedUpLayerInterfaceFactory
# from org.allbinary.graphics.font.MyFontProcessor import MyFontProcessor
# from org.allbinary.graphics.font.UpdateMyFontProcessor import UpdateMyFontProcessor
# from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
# from org.allbinary.logic.NullUtil import NullUtil
# from org.allbinary.logic.math.PrimitiveLongUtil import PrimitiveLongUtil
# from org.allbinary.util.ABHashtable import ABHashtable


def _CountedLayerInterfaceFactoryPart_NULL_COUNTED_LAYER_INTERFACE_FACTORY():
    from ab.org.allbinary.game.layer.pickup.CountedPickedUpLayerInterfaceFactory import CountedPickedUpLayerInterfaceFactory
    return CountedLayerInterfaceFactoryPart(0, CountedPickedUpLayerInterfaceFactory.NULL_COUNTED_PICKUP_LAYER_FACTORY)

lazy_static(CountedLayerInterfaceFactoryPart, "NULL_COUNTED_LAYER_INTERFACE_FACTORY", _CountedLayerInterfaceFactoryPart_NULL_COUNTED_LAYER_INTERFACE_FACTORY)

