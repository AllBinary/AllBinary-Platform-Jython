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

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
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
    def isDropAllowedAt(self, geographicMapCellPosition):
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        from ab.org.allbinary.media.graphics.geography.map.racetrack.RaceTrackGeographicMapCellType import RaceTrackGeographicMapCellType
        from ab.org.allbinary.media.graphics.geography.map.racetrack.RaceTrackGeographicMapCellTypeFactory import RaceTrackGeographicMapCellTypeFactory
        raceTrackGeographicMapCellType = self.raceTrackGeographicMap.getCellTypeAt(geographicMapCellPosition)
        raceTrackGeographicMapCellTypeFactory = self.raceTrackGeographicMapCellTypeFactory
        if raceTrackGeographicMapCellType == raceTrackGeographicMapCellTypeFactory.HORIZONTAL_STRAIGHT_ROAD_CELL_TYPE or raceTrackGeographicMapCellType == raceTrackGeographicMapCellTypeFactory.VERTICAL_STRAIGHT_ROAD_CELL_TYPE:
            return True
        return False
    

    # throws Exception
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
        lastIndex = trackedList.size() - 1
        total = 0
        ahead = 0
        for index in range(lastIndex, 0, -1):
            geographicMapCellPosition = trackedList.get(index)
            total = 0
            ahead = index
            while self.isDropAllowedAt(trackedList.get(ahead)):
                total += 1
                if total > self.STRAIGHTAWAY:
                    self.list_.add(geographicMapCellPosition)
                    break
                ahead += 1
                if ahead > lastIndex:
                    break
        size = self.list_.size()
        for index in range(size - 1, 0 - 1, -1):
            self.drop(allBinaryGameLayerManager, index)
    

    # throws Exception
    def processTick(self, allBinaryLayerManager):
        from ab.org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
        from ab.org.allbinary.time.GameTickTimeDelayHelperFactory import GameTickTimeDelayHelperFactory
        if self.timeDelayHelper.isTime(GameTickTimeDelayHelperFactory.getInstance().startTime):
            index = self.basicArrayListUtil.getRandomIndex(self.list_)
            self.drop(allBinaryLayerManager, index)
    

    # throws Exception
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


