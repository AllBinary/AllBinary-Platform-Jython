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
# package org.allbinary.media.graphics.geography.map.racetrack.drop

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.media.graphics.geography.map.racetrack.drop.RaceTrackDropCellPositionGenerator import RaceTrackDropCellPositionGenerator


@java_inherited_overloads
class RaceTrackRandomDropCellPositionGenerator(RaceTrackDropCellPositionGenerator):
    SINGLETON = None
    def _java_defaults(self):
        vars(self).setdefault("myRandomFactory", None)
        vars(self).setdefault("cellsPerRowOrColumn", 0)
        vars(self).setdefault("totalCells", 0)
        vars(self).setdefault("rowArray", None)
        vars(self).setdefault("columnArray", None)
        vars(self).setdefault("cellWidth", 0)
        vars(self).setdefault("cellHeight", 0)

    def _init_fields(self):
        from ab.org.allbinary.game.rand.MyRandomFactory import MyRandomFactory
        self.myRandomFactory = MyRandomFactory.getInstance()
        self.cellsPerRowOrColumn = 3
        self.totalCells = ((((self.cellsPerRowOrColumn * self.cellsPerRowOrColumn) + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
        self.rowArray = [0, 1, 2, 0, 1, 2, 0, 1, 2]
        self.columnArray = [0, 0, 0, 1, 1, 1, 2, 2, 2]
        if "cellWidth" not in vars(self): self.cellWidth = 0
        if "cellHeight" not in vars(self): self.cellHeight = 0
    

    @staticmethod
    def getInstance():
        return RaceTrackRandomDropCellPositionGenerator.SINGLETON
    

    def __init__(self):
        RaceTrackRandomDropCellPositionGenerator._java_defaults(self)
        super(RaceTrackRandomDropCellPositionGenerator, self).__init__()
        RaceTrackRandomDropCellPositionGenerator._init_fields(self)
    

    # throws Exception
    @java_hints(allBinaryGameLayerManager="AllBinaryGameLayerManager", geographicMapInterface="BasicGeographicMap")
    def update(self, allBinaryGameLayerManager, geographicMapInterface):
        from ab.org.allbinary.game.layer.AllBinaryGameLayerManager import AllBinaryGameLayerManager
        from ab.org.allbinary.game.layer.AllBinaryTiledLayer import AllBinaryTiledLayer
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
        java_super_call(super(RaceTrackRandomDropCellPositionGenerator, self), "update", allBinaryGameLayerManager, geographicMapInterface)
        tiledLayer = geographicMapInterface.getAllBinaryTiledLayer()
        self.cellWidth = java_divide(tiledLayer.getCellWidth(), self.cellsPerRowOrColumn)
        self.cellHeight = java_divide(tiledLayer.getCellHeight(), self.cellsPerRowOrColumn)
    

    # throws Exception
    @java_hints(allBinaryLayerManager="AllBinaryLayerManager", index="int")
    def drop(self, allBinaryLayerManager, index):
        from ab.org.allbinary.game.layer.pickup.PickedUpLayerInterfaceFactoryInterface import PickedUpLayerInterfaceFactoryInterface
        from ab.org.allbinary.game.layer.AllBinaryTiledLayer import AllBinaryTiledLayer
        from ab.org.allbinary.game.layer.drop.DropLayerFactory import DropLayerFactory
        from ab.org.allbinary.game.layer.pickup.PickupLayerCircularStaticPool import PickupLayerCircularStaticPool
        from ab.org.allbinary.game.layer.pickup.RaceTrackPickupLayer import RaceTrackPickupLayer
        from ab.org.allbinary.graphics.GPoint import GPoint
        from ab.org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        geographicMapCellPosition = self.list_.get(index)
        point = geographicMapCellPosition.getPoint()
        randomCell = self.myRandomFactory.getAbsoluteNextInt(self.totalCells)
        row = self.rowArray[randomCell]
        column = self.columnArray[randomCell]
        x = point.getX() + ((_jw if [_jw for _jw in (row * self.cellWidth,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
        y = point.getY() + ((_jw if [_jw for _jw in (column * self.cellHeight,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
        pickedUpLayerInterfaceFactory = DropLayerFactory.getInstance().getRandomInstance()
        tiledLayer = self.raceTrackGeographicMap.getAllBinaryTiledLayer()
        pickupLayer = PickupLayerCircularStaticPool.getInstance().getInstanceXYZ(pickedUpLayerInterfaceFactory, x, y, tiledLayer.getZP() + 3)
        pickupLayer.setTiledLayer(tiledLayer)
        allBinaryLayerManager.append(pickupLayer)
# from org.allbinary.game.layer.pickup.PickedUpLayerInterfaceFactoryInterface import PickedUpLayerInterfaceFactoryInterface
# from org.allbinary.game.layer.AllBinaryGameLayerManager import AllBinaryGameLayerManager
# from org.allbinary.game.layer.AllBinaryTiledLayer import AllBinaryTiledLayer
# from org.allbinary.game.layer.drop.DropLayerFactory import DropLayerFactory
# from org.allbinary.game.layer.pickup.PickupLayerCircularStaticPool import PickupLayerCircularStaticPool
# from org.allbinary.game.layer.pickup.RaceTrackPickupLayer import RaceTrackPickupLayer
# from org.allbinary.game.rand.MyRandomFactory import MyRandomFactory
# from org.allbinary.graphics.GPoint import GPoint
# from org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
# from org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
# from org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition


def _RaceTrackRandomDropCellPositionGenerator_SINGLETON():
    return RaceTrackRandomDropCellPositionGenerator()

lazy_static(RaceTrackRandomDropCellPositionGenerator, "SINGLETON", _RaceTrackRandomDropCellPositionGenerator_SINGLETON)

