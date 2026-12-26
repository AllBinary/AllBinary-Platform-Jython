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
# package org.allbinary.game.layer.item

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.game.rts.technology.event.TechEventListenerInterface import TechEventListenerInterface
from ab.org.allbinary.animation.Animation import Animation
from ab.org.allbinary.graphics.font.UpdateMyFontInterface import UpdateMyFontInterface


@java_inherited_overloads
class RTSLayerCostAnimation(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(Animation, TechEventListenerInterface, UpdateMyFontInterface))
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("primitiveLongUtil", None)
        vars(self).setdefault("DOLLAR", None)
        vars(self).setdefault("image", None)
        vars(self).setdefault("layerInterfaceFactoryInterface", None)
        vars(self).setdefault("myFontProcessor", None)
        vars(self).setdefault("costString", None)
        vars(self).setdefault("len_", 0)
        vars(self).setdefault("adjustedCostX", 0)
        vars(self).setdefault("fontHeight", 0)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.graphics.font.UpdateMyFontProcessor import UpdateMyFontProcessor
        from ab.org.allbinary.logic.NullUtil import NullUtil
        from ab.org.allbinary.logic.math.PrimitiveLongUtil import PrimitiveLongUtil
        self.logUtil = LogUtil.getInstance()
        self.primitiveLongUtil = PrimitiveLongUtil.createPowerOfTen(10000)
        self.DOLLAR = "$"
        if "image" not in vars(self): self.image = None
        if "layerInterfaceFactoryInterface" not in vars(self): self.layerInterfaceFactoryInterface = None
        self.myFontProcessor = UpdateMyFontProcessor(self)
        self.costString = NullUtil.getInstance().NULL_CHAR_ARRAY
        if "len_" not in vars(self): self.len_ = 0
        if "adjustedCostX" not in vars(self): self.adjustedCostX = 0
        self.fontHeight = 0
    

    @java_hints(image="Image", layerInterfaceFactoryInterface="CostLayerInterfaceFactoryInterface")
    def __init__(self, image, layerInterfaceFactoryInterface):
        RTSLayerCostAnimation._java_defaults(self)
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.game.layer.CostLayerInterfaceFactoryInterface import CostLayerInterfaceFactoryInterface
        super(RTSLayerCostAnimation, self).__init__()
        RTSLayerCostAnimation._init_fields(self)
        self.image = image
        self.layerInterfaceFactoryInterface = layerInterfaceFactoryInterface
        self.update()
    

    @java_hints(graphics="Graphics")
    def updateMeasurement(self, graphics):
        from ab.javax.microedition.lcdui.Font import Font
        from ab.javax.microedition.lcdui.Graphics import Graphics
        from ab.org.allbinary.graphics.font.MyFontProcessor import MyFontProcessor
        font = graphics.getFont()
        self.fontHeight = font.getHeight()
        self.adjustedCostX = font.stringWidth(self.DOLLAR)
        self.myFontProcessor = MyFontProcessor.getInstance()
    

    @java_hints(event="AllBinaryEventObject")
    def onEvent(self, event):
        from ab.org.allbinary.logic.communication.log.ForcedLogUtil import ForcedLogUtil
        from ab.org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
        from ab.org.allbinary.logic.util.event.EventStrings import EventStrings
        ForcedLogUtil.log(EventStrings.getInstance().PERFORMANCE_MESSAGE, self)
    

    @java_hints(event="AllBinaryEventObject")
    def onTechEvent(self, event):
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
        try:
            self.update()
        except Exception as e:
            commonStrings = CommonStrings.getInstance()
            self.logUtil.put(commonStrings.EXCEPTION, self, "onTechEvent", e)
    

    # throws Exception
    def update(self):
        self.len_ = 0
        self.costString = self.primitiveLongUtil.getCharArray(self.layerInterfaceFactoryInterface.getCost())
        self.len_ = self.primitiveLongUtil.getCurrentTotalDigits()
    

    @java_hints(graphics="Graphics", x="int", y="int")
    def paintXY(self, graphics, x, y):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        self.myFontProcessor.process(graphics)
        java_super_call(super(RTSLayerCostAnimation, self), "paintXY", graphics, x, y)
        adjustedCostY = self.image.getHeight() - self.fontHeight
        xa = (_jw if [_jw for _jw in (x + 2,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
        graphics.drawString(self.DOLLAR, xa, (_jw if [_jw for _jw in (y + adjustedCostY,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), 0)
        graphics.drawChars(self.costString, 0, self.len_, (_jw if [_jw for _jw in (x + self.adjustedCostX,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), (_jw if [_jw for _jw in (y + adjustedCostY,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), 0)
# from javax.microedition.lcdui.Font import Font
# from javax.microedition.lcdui.Graphics import Graphics
# from javax.microedition.lcdui.Image import Image
# from org.allbinary.game.layer.CostLayerInterfaceFactoryInterface import CostLayerInterfaceFactoryInterface
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.logic.communication.log.ForcedLogUtil import ForcedLogUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.graphics.font.MyFontProcessor import MyFontProcessor
# from org.allbinary.graphics.font.UpdateMyFontProcessor import UpdateMyFontProcessor
# from org.allbinary.logic.NullUtil import NullUtil
# from org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
# from org.allbinary.logic.math.PrimitiveLongUtil import PrimitiveLongUtil
# from org.allbinary.logic.util.event.EventStrings import EventStrings


