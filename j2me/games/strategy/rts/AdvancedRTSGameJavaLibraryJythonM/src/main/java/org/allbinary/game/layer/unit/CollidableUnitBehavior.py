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
# package org.allbinary.game.layer.unit

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_new_inner
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.game.layer.SteeringVisitor import SteeringVisitor
from ab.org.allbinary.game.layer.CollidableRTSBehavior import CollidableRTSBehavior


@java_inherited_overloads
class CollidableUnitBehavior(CollidableRTSBehavior):
    @java_inherited_overloads
    class SimpleSteeringVisitor(SteeringVisitor):

        def __init__(self):
            super(CollidableUnitBehavior.SimpleSteeringVisitor, self).__init__()
        

        @java_hints(anyType="object")
        def visit(self, anyType):
            from ab.org.allbinary.game.layer.CollidableCompositeLayer import CollidableCompositeLayer
            from ab.org.allbinary.logic.NullUtil import NullUtil
            from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
            from ab.org.allbinary.logic.java.bool.BooleanFactory import BooleanFactory
            from ab.org.allbinary.string.CommonStrings import CommonStrings
            logUtil = LogUtil.getInstance()
            try:
                ownerLayer = anyType
                if self.getList().size() > 0:
                    allbinaryLayer = self.getList().get(0)
                    clear = self._java_outer.steer(ownerLayer, allbinaryLayer)
                    if clear:
                        self.getList().clear()
                        return NullUtil.getInstance().NULL_OBJECT
                    return BooleanFactory.getInstance().TRUE
                return NullUtil.getInstance().NULL_OBJECT
            except Exception as e:
                commonStrings = CommonStrings.getInstance()
                logUtil.put(commonStrings.EXCEPTION, self, "visit", e)
                return NullUtil.getInstance().NULL_OBJECT
    def _java_defaults(self):
        vars(self).setdefault("layerPartialCellPositionsUtil", None)
        vars(self).setdefault("simpleSteeringVisitor", None)

    def _init_fields(self):
        from ab.org.allbinary.game.layer.geographic.map.LayerPartialCellPositionsUtil import LayerPartialCellPositionsUtil
        self.layerPartialCellPositionsUtil = LayerPartialCellPositionsUtil.getInstance()
        self.simpleSteeringVisitor = java_new_inner(self, CollidableUnitBehavior.SimpleSteeringVisitor)
    

    @java_hints(collidable="bool")
    def __init__(self, collidable):
        CollidableUnitBehavior._java_defaults(self)
        super(CollidableUnitBehavior, self).__init__(collidable)
        CollidableUnitBehavior._init_fields(self)
    

    # throws Exception
    @java_hints(ownerLayer="CollidableCompositeLayer", collidableInterfaceCompositeInterface="CollidableCompositeLayer")
    def collideNone(self, ownerLayer, collidableInterfaceCompositeInterface):
        from ab.org.allbinary.game.layer.unit.UnitLayer import UnitLayer
        from ab.org.allbinary.game.layer.AdvancedRTSGameLayer import AdvancedRTSGameLayer
        from ab.org.allbinary.game.layer.CollidableCompositeLayer import CollidableCompositeLayer
        self.chase(ownerLayer, collidableInterfaceCompositeInterface)
        rtsLayer = collidableInterfaceCompositeInterface
        if rtsLayer.getType() == UnitLayer.getStaticType():
            self.collideUnit(ownerLayer, rtsLayer)
    

    # throws Exception
    @java_hints(ownerLayer="CollidableCompositeLayer", collidableInterfaceCompositeInterface="CollidableCompositeLayer")
    def steer(self, ownerLayer, collidableInterfaceCompositeInterface):
        from ab.javax.microedition.lcdui.Canvas import Canvas
        from ab.org.allbinary.game.layer.CollidableCompositeLayer import CollidableCompositeLayer
        from ab.org.allbinary.game.input.event.GameKeyEventFactory import GameKeyEventFactory
        from ab.org.allbinary.math.AngleInfo import AngleInfo
        ownerUnitLayer = ownerLayer
        unitLayer = collidableInterfaceCompositeInterface
        angleInfo2 = unitLayer.getRotationAnimationInterface().getAngleInfoP()
        angleInfo = ownerUnitLayer.getRotationAnimationInterface().getAngleInfoP()
        angle = angleInfo.getAngle() - angleInfo2.getAngle()
        if angle < 90 or angle > 270:
            return True
        elif angle >= 90 or angle <= 270:
            ownerUnitLayer.getGameKeyEventList().add(GameKeyEventFactory.getInstance().getInstanceForKey(ownerUnitLayer, Canvas.RIGHT))
            return False
        raise Exception("Error")
    

    # throws Exception
    @java_hints(ownerLayer="CollidableCompositeLayer", collidableInterfaceCompositeInterface="CollidableCompositeLayer")
    def chase(self, ownerLayer, collidableInterfaceCompositeInterface):
        from ab.org.allbinary.game.layer.unit.UnitLayer import UnitLayer
        from ab.org.allbinary.game.layer.AdvancedRTSGameLayer import AdvancedRTSGameLayer
        from ab.org.allbinary.game.layer.CollidableCompositeLayer import CollidableCompositeLayer
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        rtsLayer = collidableInterfaceCompositeInterface
        if rtsLayer.getType() == UnitLayer.getStaticType():
            if not (self.simpleSteeringVisitor.getList().contains(collidableInterfaceCompositeInterface)):
                self.simpleSteeringVisitor.getList().add(collidableInterfaceCompositeInterface)
            ownerUnitLayer = ownerLayer
            list_ = ownerUnitLayer.getUnitWaypointBehavior().getSteeringVisitorList()
            if not (list_.contains(self.simpleSteeringVisitor)):
                list_.add(self.simpleSteeringVisitor)
    

    # throws Exception
    @java_hints(ownerLayer="CollidableCompositeLayer", unitLayer="UnitLayer")
    def collideUnit(self, ownerLayer, unitLayer):
        from ab.org.allbinary.game.layer.unit.UnitLayer import UnitLayer
        from ab.org.allbinary.game.layer.CollidableCompositeLayer import CollidableCompositeLayer
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.game.layer.AllBinaryTiledLayer import AllBinaryTiledLayer
        from ab.org.allbinary.game.layer.TiledLayerUtil import TiledLayerUtil
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCompositeInterface import GeographicMapCompositeInterface
        from ab.org.allbinary.media.graphics.geography.map.drop.DropCellPositionHistory import DropCellPositionHistory
        ownerUnitLayer = ownerLayer
        partialPositionList = UnitLayer.getPartialpositionlist()
        geographicMapCompositeInterface = ownerUnitLayer.allBinaryGameLayerManagerP
        geographicMapInterface = geographicMapCompositeInterface.getGeographicMapInterface()[0]
        basicGeographicMap = geographicMapInterface
        dropCellPositionHistory = DropCellPositionHistory.getInstance()
        tiledLayerUtil = TiledLayerUtil.getInstance()
        tiledLayer = basicGeographicMap.getAllBinaryTiledLayer()
        if ownerLayer.getXP() < unitLayer.getXP() and ownerLayer.getX2() > unitLayer.getXP():
            diff = ownerLayer.getWidth() + 1
            self.layerPartialCellPositionsUtil.getAllDXY(basicGeographicMap, ownerLayer, (_jw if [_jw for _jw in (-diff,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), 0, partialPositionList)
            if not (dropCellPositionHistory.anyCellPositionWithDrop(partialPositionList)):
                x = unitLayer.getXP() - diff
                y = ownerLayer.getYP()
                x = tiledLayerUtil.keepOnMapX(tiledLayer, x, ownerLayer.getWidth())
                y = tiledLayerUtil.keepOnMapY(tiledLayer, y, ownerLayer.getHeight())
                ownerLayer.setPosition(x, y, ownerLayer.getZP())
            self.layerPartialCellPositionsUtil.getAllDXY(basicGeographicMap, unitLayer, diff, 0, partialPositionList)
            if not (dropCellPositionHistory.anyCellPositionWithDrop(partialPositionList)):
                x = unitLayer.getXP() + diff
                y = unitLayer.getYP()
                x = tiledLayerUtil.keepOnMapX(tiledLayer, x, unitLayer.getWidth())
                y = tiledLayerUtil.keepOnMapY(tiledLayer, y, unitLayer.getHeight())
                unitLayer.setPosition(x, y, unitLayer.getZP())
        if ownerLayer.getYP() < unitLayer.getYP() and ownerLayer.getY2() > unitLayer.getYP():
            diff = ownerLayer.getHeight() + 1
            self.layerPartialCellPositionsUtil.getAllDXY(basicGeographicMap, ownerLayer, 0, (_jw if [_jw for _jw in (-diff,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), partialPositionList)
            if not (dropCellPositionHistory.anyCellPositionWithDrop(partialPositionList)):
                x = ownerLayer.getXP()
                y = unitLayer.getYP() - diff
                x = tiledLayerUtil.keepOnMapX(tiledLayer, x, ownerLayer.getWidth())
                y = tiledLayerUtil.keepOnMapY(tiledLayer, y, ownerLayer.getHeight())
                ownerLayer.setPosition(x, y, ownerLayer.getZP())
            self.layerPartialCellPositionsUtil.getAllDXY(basicGeographicMap, unitLayer, 0, diff, partialPositionList)
            if not (dropCellPositionHistory.anyCellPositionWithDrop(partialPositionList)):
                x = unitLayer.getXP()
                y = unitLayer.getYP() + diff
                x = tiledLayerUtil.keepOnMapX(tiledLayer, x, unitLayer.getWidth())
                y = tiledLayerUtil.keepOnMapY(tiledLayer, y, unitLayer.getHeight())
                unitLayer.setPosition(x, y, unitLayer.getZP())
# from javax.microedition.lcdui.Canvas import Canvas
# from org.allbinary.game.layer.AdvancedRTSGameLayer import AdvancedRTSGameLayer
# from org.allbinary.game.layer.CollidableCompositeLayer import CollidableCompositeLayer
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.game.input.event.GameKeyEventFactory import GameKeyEventFactory
# from org.allbinary.game.layer.AllBinaryTiledLayer import AllBinaryTiledLayer
# from org.allbinary.game.layer.TiledLayerUtil import TiledLayerUtil
# from org.allbinary.game.layer.geographic.map.LayerPartialCellPositionsUtil import LayerPartialCellPositionsUtil
# from org.allbinary.logic.NullUtil import NullUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.java.bool.BooleanFactory import BooleanFactory
# from org.allbinary.math.AngleInfo import AngleInfo
# from org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
# from org.allbinary.media.graphics.geography.map.GeographicMapCompositeInterface import GeographicMapCompositeInterface
# from org.allbinary.media.graphics.geography.map.drop.DropCellPositionHistory import DropCellPositionHistory
# from org.allbinary.string.CommonStrings import CommonStrings


