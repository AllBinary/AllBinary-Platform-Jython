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
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.media.graphics.geography.map.racetrack.drop.RaceTrackDropCellPositionGenerator import RaceTrackDropCellPositionGenerator


@java_inherited_overloads
class RaceTrackAdjacentDropCellPositionGenerator(RaceTrackDropCellPositionGenerator):
    SINGLETON = None
    def _java_defaults(self):
        vars(self).setdefault("layerCoveringCellPositionsUtil", None)
        vars(self).setdefault("groupCommonFactory", None)
        vars(self).setdefault("surroundingCellPositions", None)
        vars(self).setdefault("hashtable", None)
        vars(self).setdefault("geographicMapDirectionUtil", None)

    def _init_fields(self):
        from ab.org.allbinary.game.identification.GroupCommonFactory import GroupCommonFactory
        from ab.org.allbinary.game.layer.geographic.map.LayerCoveringCellPositionsUtil import LayerCoveringCellPositionsUtil
        from ab.org.allbinary.logic.StdUtil import StdUtil
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapDirectionUtil import GeographicMapDirectionUtil
        self.layerCoveringCellPositionsUtil = LayerCoveringCellPositionsUtil.getInstance()
        self.groupCommonFactory = GroupCommonFactory.getInstance()
        self.surroundingCellPositions = [None] * (4)
        self.hashtable = StdUtil.getInstance().createHashtable()
        self.geographicMapDirectionUtil = GeographicMapDirectionUtil.getInstance()
    

    @staticmethod
    def getInstance():
        from ab.org.allbinary.media.graphics.geography.map.drop.DropCellPositionGeneratorInterface import DropCellPositionGeneratorInterface
        return RaceTrackAdjacentDropCellPositionGenerator.SINGLETON
    

    def __init__(self):
        RaceTrackAdjacentDropCellPositionGenerator._java_defaults(self)
        super(RaceTrackAdjacentDropCellPositionGenerator, self).__init__()
        RaceTrackAdjacentDropCellPositionGenerator._init_fields(self)
    

    # throws Exception
    @java_hints(column="int", row="int")
    def getFirstNonRoadAdjacentCellPosition(self, column, row):
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMapCellPositionFactory import BasicGeographicMapCellPositionFactory
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        from ab.org.allbinary.media.graphics.geography.map.SimpleGeographicMapCellPositionFactory import SimpleGeographicMapCellPositionFactory
        from ab.org.allbinary.media.graphics.geography.map.racetrack.BaseRaceTrackGeographicMap import BaseRaceTrackGeographicMap
        from ab.org.allbinary.media.graphics.geography.map.racetrack.RaceTrackGeographicMapCellType import RaceTrackGeographicMapCellType
        from ab.org.allbinary.media.graphics.geography.map.racetrack.RaceTrackGeographicMapCellTypeFactory import RaceTrackGeographicMapCellTypeFactory
        nonRoadGeographicMapCellPosition = SimpleGeographicMapCellPositionFactory.NULL_GEOGRAPHIC_MAP_CELL_POSITION
        geographicMapCellPositionFactory = self.raceTrackGeographicMap.getGeographicMapCellPositionFactory()
        self.surroundingCellPositions.__setitem__(0, geographicMapCellPositionFactory.getAt(column, (_jw if [_jw for _jw in (row - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)))
        self.surroundingCellPositions.__setitem__(1, geographicMapCellPositionFactory.getAt(column, (_jw if [_jw for _jw in (row + 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)))
        self.surroundingCellPositions.__setitem__(2, geographicMapCellPositionFactory.getAt((_jw if [_jw for _jw in (column - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), row))
        self.surroundingCellPositions.__setitem__(3, geographicMapCellPositionFactory.getAt((_jw if [_jw for _jw in (column + 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), row))
        baseRaceTrackGeographicMap = self.raceTrackGeographicMap
        raceTrackGeographicMapCellTypeFactory = baseRaceTrackGeographicMap.getGeographicMapCellTypeFactory()
        geographicMapCellPosition = None
        raceTrackGeographicMapCellType = None
        index = len(self.surroundingCellPositions)
        while [index for index in (index - 1 if index > -1073741823 else (index - 1 if index != -2147483648 else 2147483647),)][0] >= 0:
            geographicMapCellPosition = self.surroundingCellPositions[index]
            raceTrackGeographicMapCellType = self.raceTrackGeographicMap.getCellTypeAt(geographicMapCellPosition)
            if not (raceTrackGeographicMapCellTypeFactory.isPath(raceTrackGeographicMapCellType)):
                nonRoadGeographicMapCellPosition = geographicMapCellPosition
                break
        return nonRoadGeographicMapCellPosition
    

    # throws Exception
    @java_hints(allBinaryGameLayerManager="AllBinaryGameLayerManager", geographicMapInterface="BasicGeographicMap")
    def update(self, allBinaryGameLayerManager, geographicMapInterface):
        from ab.org.allbinary.game.layer.AllBinaryGameLayerManager import AllBinaryGameLayerManager
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
        self.hashtable.put(AllBinaryGameLayerManager.ID, allBinaryGameLayerManager)
        java_super_call(super(RaceTrackAdjacentDropCellPositionGenerator, self), "update", allBinaryGameLayerManager, geographicMapInterface)
    

    # throws Exception
    @java_hints(allBinaryLayerManager="AllBinaryLayerManager", index="int")
    def drop(self, allBinaryLayerManager, index):
        from ab.org.allbinary.media.graphics.geography.map.racetrack.drop.RaceTrackAdjacentDropLayerFactory import RaceTrackAdjacentDropLayerFactory
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.org.allbinary.direction.Direction import Direction
        from ab.org.allbinary.direction.DirectionFactory import DirectionFactory
        from ab.org.allbinary.game.identification.BasicGroupFactory import BasicGroupFactory
        from ab.org.allbinary.graphics.GPoint import GPoint
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        from ab.org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellType import GeographicMapCellType
        from ab.org.allbinary.media.graphics.geography.map.drop.DropCellPositionHistory import DropCellPositionHistory
        from ab.org.allbinary.media.graphics.geography.map.racetrack.BaseRaceTrackGeographicMap import BaseRaceTrackGeographicMap
        geographicMapCellPosition = self.list_.get(index)
        randomGeographicMapCellPosition = self.getFirstNonRoadAdjacentCellPosition(geographicMapCellPosition.getColumn(), geographicMapCellPosition.getRow())
        if randomGeographicMapCellPosition is None:
            return
        dropCellPositionHistory = DropCellPositionHistory.getInstance()
        if not (dropCellPositionHistory.isCellPositionWithDrop(geographicMapCellPosition)):
            direction = self.geographicMapDirectionUtil.getDirectionFromCellPositionToAdjacentCellPosition(randomGeographicMapCellPosition, geographicMapCellPosition)
            objectCanBeNull = self.hashtable.get(self.groupCommonFactory.ID)
            if objectCanBeNull is not None:
                pass
            else:
                self.hashtable.put(self.groupCommonFactory.ID, BasicGroupFactory.getInstance().NONE_ARRAY)
            self.hashtable.put(DirectionFactory.getInstance().NAME, direction)
            point = randomGeographicMapCellPosition.getPoint()
            x = point.getX()
            y = point.getY()
            z = point.getZ()
            layerInterface = RaceTrackAdjacentDropLayerFactory.getInstance().getRandomInstance().getNextInstance(self.hashtable, x, y, z)
            baseRaceTrackGeographicMap = self.raceTrackGeographicMap
            list_ = self.layerCoveringCellPositionsUtil.getAll(baseRaceTrackGeographicMap, randomGeographicMapCellPosition, layerInterface, BasicArrayListD())
            if dropCellPositionHistory.anyCellPositionWithDrop(list_):
                return
            geographicMapCellType = None
            index2 = list_.size()
            while [index2 for index2 in (index2 - 1 if index2 > -1073741823 else (index2 - 1 if index2 != -2147483648 else 2147483647),)][0] >= 0:
                geographicMapCellType = self.raceTrackGeographicMap.getCellTypeAt(list_.get(index2))
                if self.raceTrackGeographicMapCellTypeFactory.isPath(geographicMapCellType):
                    return
            dropCellPositionHistory.addAll(list_, layerInterface)
            allBinaryLayerManager.append(layerInterface)
# from org.allbinary.game.identification.GroupCommonFactory import GroupCommonFactory
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.direction.Direction import Direction
# from org.allbinary.direction.DirectionFactory import DirectionFactory
# from org.allbinary.game.identification.BasicGroupFactory import BasicGroupFactory
# from org.allbinary.game.layer.AllBinaryGameLayerManager import AllBinaryGameLayerManager
# from org.allbinary.game.layer.geographic.map.LayerCoveringCellPositionsUtil import LayerCoveringCellPositionsUtil
# from org.allbinary.graphics.GPoint import GPoint
# from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
# from org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
# from org.allbinary.media.graphics.geography.map.BasicGeographicMapCellPositionFactory import BasicGeographicMapCellPositionFactory
# from org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
# from org.allbinary.media.graphics.geography.map.GeographicMapCellType import GeographicMapCellType
# from org.allbinary.media.graphics.geography.map.GeographicMapDirectionUtil import GeographicMapDirectionUtil
# from org.allbinary.media.graphics.geography.map.SimpleGeographicMapCellPositionFactory import SimpleGeographicMapCellPositionFactory
# from org.allbinary.media.graphics.geography.map.drop.DropCellPositionGeneratorInterface import DropCellPositionGeneratorInterface
# from org.allbinary.media.graphics.geography.map.drop.DropCellPositionHistory import DropCellPositionHistory
# from org.allbinary.media.graphics.geography.map.racetrack.BaseRaceTrackGeographicMap import BaseRaceTrackGeographicMap
# from org.allbinary.media.graphics.geography.map.racetrack.RaceTrackGeographicMapCellType import RaceTrackGeographicMapCellType
# from org.allbinary.media.graphics.geography.map.racetrack.RaceTrackGeographicMapCellTypeFactory import RaceTrackGeographicMapCellTypeFactory
# from org.allbinary.util.ABHashtable import ABHashtable


def _RaceTrackAdjacentDropCellPositionGenerator_SINGLETON():
    return RaceTrackAdjacentDropCellPositionGenerator()

lazy_static(RaceTrackAdjacentDropCellPositionGenerator, "SINGLETON", _RaceTrackAdjacentDropCellPositionGenerator_SINGLETON)

