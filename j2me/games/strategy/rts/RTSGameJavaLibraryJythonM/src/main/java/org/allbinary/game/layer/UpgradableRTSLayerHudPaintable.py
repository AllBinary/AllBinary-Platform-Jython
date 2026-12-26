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

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.game.layer.SelectionHudPaintable import SelectionHudPaintable


@java_inherited_overloads
class UpgradableRTSLayerHudPaintable(SelectionHudPaintable):
    instance = None
    def _java_defaults(self):
        vars(self).setdefault("PERCENT", None)
        vars(self).setdefault("rtsLayer", None)
        vars(self).setdefault("costY", 0)
        vars(self).setdefault("costY1", 0)
        vars(self).setdefault("percentCompleteX2", 0)
        vars(self).setdefault("rtsLayerCompositePaintableLateInit", None)
        vars(self).setdefault("charHeight", 0)
        vars(self).setdefault("charWidth", 0)
        vars(self).setdefault("percentComplete", 0)
        vars(self).setdefault("percentCompleteX", 0)
        vars(self).setdefault("percentCompleteArray", None)
        vars(self).setdefault("currentTotalDigits", 0)

    def _init_fields(self):
        from ab.org.allbinary.game.layer.special.CollidableDestroyableDamageableLayer import CollidableDestroyableDamageableLayer
        from ab.org.allbinary.logic.java.character.CharArrayFactory import CharArrayFactory
        self.PERCENT = "%"
        self.rtsLayer = CollidableDestroyableDamageableLayer.getNullInstance()
        if "costY" not in vars(self): self.costY = 0
        if "costY1" not in vars(self): self.costY1 = 0
        if "percentCompleteX2" not in vars(self): self.percentCompleteX2 = 0
        if "rtsLayerCompositePaintableLateInit" not in vars(self): self.rtsLayerCompositePaintableLateInit = None
        if "charHeight" not in vars(self): self.charHeight = 0
        if "charWidth" not in vars(self): self.charWidth = 0
        if "percentComplete" not in vars(self): self.percentComplete = 0
        if "percentCompleteX" not in vars(self): self.percentCompleteX = 0
        self.percentCompleteArray = CharArrayFactory.getInstance().getZeroCharArray()
        if "currentTotalDigits" not in vars(self): self.currentTotalDigits = 0
    

    @staticmethod
    def getInstance():
        return UpgradableRTSLayerHudPaintable.instance
    

    def __init__(self):
        UpgradableRTSLayerHudPaintable._java_defaults(self)
        super(UpgradableRTSLayerHudPaintable, self).__init__()
        UpgradableRTSLayerHudPaintable._init_fields(self)
    

    @java_hints(graphics="Graphics")
    def updateMeasurement(self, graphics):
        from ab.javax.microedition.lcdui.Font import Font
        from ab.javax.microedition.lcdui.Graphics import Graphics
        from ab.org.allbinary.graphics.font.MyFontProcessor import MyFontProcessor
        java_super_call(super(UpgradableRTSLayerHudPaintable, self), "updateMeasurement", graphics)
        font = graphics.getFont()
        self.charHeight = font.getHeight()
        self.charWidth = MyFontProcessor.defaultCharWidth(font)
    

    def update(self):
        from ab.org.allbinary.game.layer.RTSLayerCompositePaintable import RTSLayerCompositePaintable
        from ab.org.allbinary.game.layer.UpgradableWideRTSLayerPaintable import UpgradableWideRTSLayerPaintable
        from ab.org.allbinary.graphics.displayable.DisplayInfoSingleton import DisplayInfoSingleton
        from ab.org.allbinary.input.motion.button.CommonButtons import CommonButtons
        java_super_call(super(UpgradableRTSLayerHudPaintable, self), "update")
        commonButtons = CommonButtons.getInstance()
        self.costY = ((_jw if [_jw for _jw in (self.y + commonButtons.STANDARD_BUTTON_SIZE,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
        self.costY1 = ((_jw if [_jw for _jw in (self.y + commonButtons.STANDARD_BUTTON_SIZE - self.charHeight,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
        self.percentCompleteX2 = (_jw if [_jw for _jw in (self.imageX + commonButtons.STANDARD_BUTTON_SIZE - self.charWidth,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
        displayInfoSingleton = DisplayInfoSingleton.getInstance()
        if displayInfoSingleton.getLastWidth() > 320:
            self.rtsLayerCompositePaintableLateInit = UpgradableWideRTSLayerPaintable(self)
        else:
            self.rtsLayerCompositePaintableLateInit = RTSLayerCompositePaintable(self)
    

    def updateSelectionInfo(self):
        rtsLayer = self.getRtsLayer()
        self.rtsLayerCompositePaintableLateInit.update(rtsLayer)
        self.setAnimationInterface(rtsLayer.getVerticleBuildAnimationInterface())
        self.setName(rtsLayer.getName())
    

    def updateInfo(self):
        rtsLayer = self.getRtsLayer()
        self.percentComplete = rtsLayer.getPercentComplete()
        if self.percentComplete < 10:
            self.percentCompleteX = 32
        elif self.percentComplete < 100:
            self.percentCompleteX = 24
        else:
            self.percentCompleteX = 16
        self.percentCompleteArray = self.getPrimitiveLongUtil().getCharArray(self.percentComplete)
        self.currentTotalDigits = self.getPrimitiveLongUtil().getCurrentTotalDigits()
    

    @java_hints(graphics="Graphics")
    def paint(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        java_super_call(super(UpgradableRTSLayerHudPaintable, self), "paint", graphics)
        self.rtsLayerCompositePaintableLateInit.paint(graphics)
        graphics.drawChars(self.percentCompleteArray, 0, self.currentTotalDigits, (_jw if [_jw for _jw in (self.imageX + self.percentCompleteX,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), self.costY, 0)
        graphics.drawString(self.PERCENT, self.percentCompleteX2, self.costY, 0)
        self.getAnimationInterface().paintXY(graphics, self.imageX, self.y)
    

    @java_hints(rtsLayer="RTSLayer")
    def setRtsLayer(self, rtsLayer):
        self.rtsLayer = rtsLayer
    

    def getRtsLayer(self):
        from ab.org.allbinary.game.layer.special.CollidableDestroyableDamageableLayer import CollidableDestroyableDamageableLayer
        return self.rtsLayer
# from javax.microedition.lcdui.Font import Font
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.game.layer.special.CollidableDestroyableDamageableLayer import CollidableDestroyableDamageableLayer
# from org.allbinary.logic.java.character.CharArrayFactory import CharArrayFactory
# from org.allbinary.graphics.displayable.DisplayInfoSingleton import DisplayInfoSingleton
# from org.allbinary.graphics.font.MyFontProcessor import MyFontProcessor
# from org.allbinary.input.motion.button.CommonButtons import CommonButtons


def _UpgradableRTSLayerHudPaintable_instance():
    return UpgradableRTSLayerHudPaintable()

lazy_static(UpgradableRTSLayerHudPaintable, "instance", _UpgradableRTSLayerHudPaintable_instance)

