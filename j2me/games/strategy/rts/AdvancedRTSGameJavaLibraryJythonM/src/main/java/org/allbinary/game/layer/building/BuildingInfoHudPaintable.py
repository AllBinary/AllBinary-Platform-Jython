# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2006 AllBinary 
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
# package org.allbinary.game.layer.building

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.game.ag.layer.hud.basic.NumberStringHud import NumberStringHud
from ab.org.allbinary.game.layer.SelectionHudPaintable import SelectionHudPaintable


@java_inherited_overloads
class BuildingInfoHudPaintable(SelectionHudPaintable):
    instance = None
    @java_inherited_overloads
    class BuildingNumberHud(NumberStringHud):
        def _java_defaults(self):
            vars(self).setdefault("baseTextX", 0)
            vars(self).setdefault("baseY", 0)
            vars(self).setdefault("row", 0)
            vars(self).setdefault("prefixLength", 0)
            vars(self).setdefault("positionBeforeMeasurement", False)

        def _init_fields(self):
            if "baseTextX" not in vars(self): self.baseTextX = 0
            if "baseY" not in vars(self): self.baseY = 0
            if "row" not in vars(self): self.row = 0
            if "prefixLength" not in vars(self): self.prefixLength = 0
            if "positionBeforeMeasurement" not in vars(self): self.positionBeforeMeasurement = False
        

        @java_hints(label="str", maximum="int", basicHudFactory="BasicHudFactory", basicColor="BasicColor", baseTextX="int", baseY="int", row="int", prefixLength="int", positionBeforeMeasurement="bool")
        def __init__(self, label, maximum, basicHudFactory, basicColor, baseTextX, baseY, row, prefixLength, positionBeforeMeasurement):
            BuildingInfoHudPaintable.BuildingNumberHud._java_defaults(self)
            from ab.org.allbinary.game.graphics.hud.BasicHudFactory import BasicHudFactory
            from ab.org.allbinary.graphics.color.BasicColor import BasicColor
            super(BuildingInfoHudPaintable.BuildingNumberHud, self).__init__(label, maximum, basicHudFactory.ABSOLUTE, basicHudFactory.HORIZONTAL, 0, basicColor)
            BuildingInfoHudPaintable.BuildingNumberHud._init_fields(self)
            self.baseTextX = baseTextX
            self.baseY = baseY
            self.row = row
            self.prefixLength = prefixLength
            self.positionBeforeMeasurement = positionBeforeMeasurement
        

        @java_hints(graphics="Graphics")
        def updateMeasurement(self, graphics):
            from ab.javax.microedition.lcdui.Font import Font
            from ab.javax.microedition.lcdui.Graphics import Graphics
            if not (self.positionBeforeMeasurement):
                java_super_call(super(BuildingInfoHudPaintable.BuildingNumberHud, self), "updateMeasurement", graphics)
            font = graphics.getFont()
            self.updateMaxWidth = self.baseTextX + self.prefixLength * font.getHeight()
            self.updateMaxHeight = self.baseY + self.row * font.getHeight()
            if self.positionBeforeMeasurement:
                java_super_call(super(BuildingInfoHudPaintable.BuildingNumberHud, self), "updateMeasurement", graphics)
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("HEALTH", None)
        vars(self).setdefault("productivityHud", None)
        vars(self).setdefault("efficiencyHud", None)
        vars(self).setdefault("healthHud", None)
        vars(self).setdefault("maxHealthHud", None)
        vars(self).setdefault("rtsLayer", None)
        vars(self).setdefault("currentHealth", 0)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.game.layer.NullPathFindingLayer import NullPathFindingLayer
        self.logUtil = LogUtil.getInstance()
        self.HEALTH = "Health:"
        if "productivityHud" not in vars(self): self.productivityHud = None
        if "efficiencyHud" not in vars(self): self.efficiencyHud = None
        if "healthHud" not in vars(self): self.healthHud = None
        if "maxHealthHud" not in vars(self): self.maxHealthHud = None
        self.rtsLayer = NullPathFindingLayer.NULL_PATH_FINDING_LAYER
        self.currentHealth = 0
    

    @staticmethod
    def getInstance():
        return BuildingInfoHudPaintable.instance
    

    def __init__(self):
        BuildingInfoHudPaintable._java_defaults(self)
        from ab.org.allbinary.game.ag.layer.hud.basic.NumberStringHudFactory import NumberStringHudFactory
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.org.allbinary.game.graphics.hud.BasicHudFactory import BasicHudFactory
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        super(BuildingInfoHudPaintable, self).__init__()
        BuildingInfoHudPaintable._init_fields(self)
        numberStringHudFactory = NumberStringHudFactory.getInstance()
        productivityHud = numberStringHudFactory.NULL_NUMBER_STRING_HUD
        efficiencyHud = numberStringHudFactory.NULL_NUMBER_STRING_HUD
        healthHud = numberStringHudFactory.NULL_NUMBER_STRING_HUD
        maxHealthHud = numberStringHudFactory.NULL_NUMBER_STRING_HUD
        try:
            basicHudFactory = BasicHudFactory.getInstance()
            basicColor = self.getBasicColorP()
            textX = self.textX
            y = self.y
            productivityHud = BuildingInfoHudPaintable.BuildingNumberHud("Productivity:", 999, basicHudFactory, basicColor, textX, y, 1, 0, True)
            efficiencyHud = BuildingInfoHudPaintable.BuildingNumberHud("Efficiency:", 999, basicHudFactory, basicColor, textX, y, 2, 0, False)
            healthHud = BuildingInfoHudPaintable.BuildingNumberHud(self.HEALTH, 99999, basicHudFactory, basicColor, textX, y, 3, 0, True)
            maxHealthHud = BuildingInfoHudPaintable.BuildingNumberHud("/ ", 99999, basicHudFactory, basicColor, textX, y, 3, (_jw if [_jw for _jw in (len(self.HEALTH) + 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), False)
        except Exception as e:
            commonStrings = CommonStrings.getInstance()
            self.logUtil.put(commonStrings.EXCEPTION, self, commonStrings.CONSTRUCTOR, e)
        self.productivityHud = productivityHud
        self.efficiencyHud = efficiencyHud
        self.healthHud = healthHud
        self.maxHealthHud = maxHealthHud
    

    @java_hints(graphics="Graphics")
    def updateMeasurement(self, graphics):
        from ab.javax.microedition.lcdui.Font import Font
        from ab.javax.microedition.lcdui.Graphics import Graphics
        from ab.org.allbinary.graphics.font.MyFontProcessor import MyFontProcessor
        from ab.org.allbinary.logic.math.MathUtil import MathUtil
        font = graphics.getFont()
        totalLength = len(self.HEALTH) + MathUtil.getInstance().getTotalDigits(self.currentHealth)
        self.maxHealthHud.setX(self.textX + MyFontProcessor.defaultStringWidth(font, totalLength))
        self.myFontProcessor = MyFontProcessor.getInstance()
    

    @java_hints(basicColor="BasicColor")
    def setBasicColorP(self, basicColor):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        java_super_call(super(BuildingInfoHudPaintable, self), "setBasicColorP", basicColor)
        self.productivityHud.setBasicColorP(basicColor)
        self.efficiencyHud.setBasicColorP(basicColor)
        self.healthHud.setBasicColorP(basicColor)
        self.maxHealthHud.setBasicColorP(basicColor)
    

    @java_hints(graphics="Graphics")
    def paint(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        java_super_call(super(BuildingInfoHudPaintable, self), "paint", graphics)
        self.myFontProcessor.process(graphics)
        self.productivityHud.paint(graphics)
        self.efficiencyHud.paint(graphics)
        self.healthHud.paint(graphics)
        self.maxHealthHud.paint(graphics)
        self.getAnimationInterface().paintXY(graphics, self.imageX, self.y)
    

    def updateSelectionInfo(self):
        buildingLayer = self.rtsLayer
        self.setName(buildingLayer.getName())
        self.setAnimationInterface(buildingLayer.getVerticleBuildAnimationInterface())
        self.productivityHud.set(buildingLayer.getProductivity())
        self.efficiencyHud.set(java_divide(buildingLayer.getEfficiency(), 100))
        self.currentHealth = buildingLayer.getHealthInterface().getHealth()
        self.healthHud.set(self.currentHealth)
        self.myFontProcessor = self.updateMyFontProcessor
        self.maxHealthHud.set(buildingLayer.getHealthInterface().getMaxHealth())
    

    @java_hints(rtsLayer="PathFindingLayerInterface")
    def setRtsLayer(self, rtsLayer):
        from ab.org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
        self.rtsLayer = rtsLayer
# from javax.microedition.lcdui.Font import Font
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.game.ag.layer.hud.basic.NumberStringHudFactory import NumberStringHudFactory
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.game.graphics.hud.BasicHudFactory import BasicHudFactory
# from org.allbinary.game.layer.NullPathFindingLayer import NullPathFindingLayer
# from org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
# from org.allbinary.graphics.color.BasicColor import BasicColor
# from org.allbinary.graphics.font.MyFontProcessor import MyFontProcessor
# from org.allbinary.logic.math.MathUtil import MathUtil


def _BuildingInfoHudPaintable_instance():
    return BuildingInfoHudPaintable()

lazy_static(BuildingInfoHudPaintable, "instance", _BuildingInfoHudPaintable_instance)

