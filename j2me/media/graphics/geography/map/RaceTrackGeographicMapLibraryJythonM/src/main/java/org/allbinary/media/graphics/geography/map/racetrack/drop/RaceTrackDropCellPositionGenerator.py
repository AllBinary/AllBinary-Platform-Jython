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

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.media.graphics.geography.map.drop.BaseDropCellPositionGenerator import BaseDropCellPositionGenerator


@java_inherited_overloads
class RaceTrackDropCellPositionGenerator(BaseDropCellPositionGenerator):
    def _java_defaults(self):
        vars(self).setdefault("list_", None)
        vars(self).setdefault("timeDelayHelper", None)
        vars(self).setdefault("STRAIGHTAWAY", 0)
        vars(self).setdefault("raceTrackGeographicMap", None)
        vars(self).setdefault("raceTrackGeographicMapCellTypeFactory", None)
        vars(self).setdefault("basicArrayListUtil", None)

    def _init_fields(self):
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.org.allbinary.util.BasicArrayListUtil import BasicArrayListUtil
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellTypeFactory import GeographicMapCellTypeFactory
        from ab.org.allbinary.media.graphics.geography.map.racetrack.NullRaceTrackGeographicMap import NullRaceTrackGeographicMap
        self.list_ = BasicArrayListD()
        if "timeDelayHelper" not in vars(self): self.timeDelayHelper = None
        self.STRAIGHTAWAY = 4
        self.raceTrackGeographicMap = NullRaceTrackGeographicMap.NULL_RACE_TRACK_GEOGRAPHIC_MAP
        self.raceTrackGeographicMapCellTypeFactory = GeographicMapCellTypeFactory.getInstance()
        self.basicArrayListUtil = BasicArrayListUtil.getInstance()
    

    def __init__(self):
        RaceTrackDropCellPositionGenerator._java_defaults(self)
        from ab.org.allbinary.time.TimeDelayHelper import TimeDelayHelper
        super(RaceTrackDropCellPositionGenerator, self).__init__()
        RaceTrackDropCellPositionGenerator._init_fields(self)
        self.timeDelayHelper = TimeDelayHelper(10000)
    

    def init(self):
        self.list_.clear()
    

    # throws Exception
    @java_hints(geographicMapCellPosition="GeographicMapCellPosition")
    def isDropAllowedAt(self, geographicMapCellPosition):
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        from ab.org.allbinary.media.graphics.geography.map.racetrack.RaceTrackGeographicMapCellType import RaceTrackGeographicMapCellType
        from ab.org.allbinary.media.graphics.geography.map.racetrack.RaceTrackGeographicMapCellTypeFactory import RaceTrackGeographicMapCellTypeFactory
        raceTrackGeographicMapCellType = self.raceTrackGeographicMap.getCellTypeAt(geographicMapCellPosition)
        raceTrackGeographicMapCellTypeFactory = self.raceTrackGeographicMapCellTypeFactory
        if raceTrackGeographicMapCellType is raceTrackGeographicMapCellTypeFactory.HORIZONTAL_STRAIGHT_ROAD_CELL_TYPE or raceTrackGeographicMapCellType is raceTrackGeographicMapCellTypeFactory.VERTICAL_STRAIGHT_ROAD_CELL_TYPE:
            return True
        return False
    

    # throws Exception
    @java_hints(allBinaryGameLayerManager="AllBinaryGameLayerManager", geographicMapInterface="BasicGeographicMap")
    def update(self, allBinaryGameLayerManager, geographicMapInterface):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.game.layer.AllBinaryGameLayerManager import AllBinaryGameLayerManager
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellHistory import GeographicMapCellHistory
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        from ab.org.allbinary.media.graphics.geography.map.racetrack.BaseRaceTrackGeographicMap import BaseRaceTrackGeographicMap
        from ab.org.allbinary.media.graphics.geography.map.racetrack.RaceTrackGeographicMapCellTypeFactory import RaceTrackGeographicMapCellTypeFactory
        from ab.org.allbinary.media.graphics.geography.map.racetrack.RaceTrackRoadsGeographicMapCellHistoryFactory import RaceTrackRoadsGeographicMapCellHistoryFactory
        self.init()
        baseRaceTrackGeographicMap = geographicMapInterface
        self.raceTrackGeographicMap = baseRaceTrackGeographicMap
        self.raceTrackGeographicMapCellTypeFactory = baseRaceTrackGeographicMap.getGeographicMapCellTypeFactory()
        roadGeographicMapCellHistory = RaceTrackRoadsGeographicMapCellHistoryFactory.getInstance()
        trackedList = roadGeographicMapCellHistory.getTracked()
        geographicMapCellPosition = None
        lastIndex = (_jw if [_jw for _jw in (trackedList.size() - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
        total = 0
        ahead = 0
        for index in range(lastIndex, 0, -1):
            geographicMapCellPosition = trackedList.get(index)
            total = 0
            ahead = index
            while self.isDropAllowedAt(trackedList.get(ahead)):
                total = total + 1 if total != 2147483647 else -2147483648
                if total > self.STRAIGHTAWAY:
                    self.list_.add(geographicMapCellPosition)
                    break
                ahead = ahead + 1 if ahead != 2147483647 else -2147483648
                if ahead > lastIndex:
                    break
        size = self.list_.size()
        for index in range((_jw if [_jw for _jw in (size - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), 0 - 1, -1):
            self.drop(allBinaryGameLayerManager, index)
    

    # throws Exception
    @java_hints(allBinaryLayerManager="AllBinaryLayerManager")
    def processTick(self, allBinaryLayerManager):
        from ab.org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
        from ab.org.allbinary.time.GameTickTimeDelayHelperFactory import GameTickTimeDelayHelperFactory
        if self.timeDelayHelper.isTime(GameTickTimeDelayHelperFactory.getInstance().startTime):
            index = self.basicArrayListUtil.getRandomIndex(self.list_)
            self.drop(allBinaryLayerManager, index)
    

    # throws Exception
    @java_hints(allBinaryLayerManager="AllBinaryLayerManager", index="int")
    def drop(self, allBinaryLayerManager, index):
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
        raise Exception(CommonStrings.getInstance().NOT_IMPLEMENTED)
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.util.BasicArrayListUtil import BasicArrayListUtil
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.game.layer.AllBinaryGameLayerManager import AllBinaryGameLayerManager
# from org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
# from org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
# from org.allbinary.media.graphics.geography.map.GeographicMapCellHistory import GeographicMapCellHistory
# from org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
# from org.allbinary.media.graphics.geography.map.GeographicMapCellTypeFactory import GeographicMapCellTypeFactory
# from org.allbinary.media.graphics.geography.map.racetrack.BaseRaceTrackGeographicMap import BaseRaceTrackGeographicMap
# from org.allbinary.media.graphics.geography.map.racetrack.NullRaceTrackGeographicMap import NullRaceTrackGeographicMap
# from org.allbinary.media.graphics.geography.map.racetrack.RaceTrackGeographicMapCellType import RaceTrackGeographicMapCellType
# from org.allbinary.media.graphics.geography.map.racetrack.RaceTrackGeographicMapCellTypeFactory import RaceTrackGeographicMapCellTypeFactory
# from org.allbinary.media.graphics.geography.map.racetrack.RaceTrackGeographicMapInterface import RaceTrackGeographicMapInterface
# from org.allbinary.media.graphics.geography.map.racetrack.RaceTrackRoadsGeographicMapCellHistoryFactory import RaceTrackRoadsGeographicMapCellHistoryFactory
# from org.allbinary.time.GameTickTimeDelayHelperFactory import GameTickTimeDelayHelperFactory
# from org.allbinary.time.TimeDelayHelper import TimeDelayHelper


