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
# package org.allbinary.media.graphics.geography.map.racetrack

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_new_inner
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPositionFactoryInitVisitorInterface import GeographicMapCellPositionFactoryInitVisitorInterface


class BasePathFindingInfoFactory(object):

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()

    def __init__(self):
        BasePathFindingInfoFactory._init_fields(self)
    

    # throws Exception
    @java_hints(geographicMapInterface="BasicGeographicMap", pathFindingInfo="PathFindingInfo", mapArray="list[list[int]]")
    def init(self, geographicMapInterface, pathFindingInfo, mapArray):
        from ab.org.allbinary.media.graphics.geography.map.racetrack.RaceTrackRoadsGeographicMapCellHistoryFactory import RaceTrackRoadsGeographicMapCellHistoryFactory
        from ab.org.allbinary.game.layer.AllBinaryTiledLayer import AllBinaryTiledLayer
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellTypeFactory import GeographicMapCellTypeFactory
        from ab.org.allbinary.media.graphics.geography.pathfinding.PathFindingInfo import PathFindingInfo
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        class RaceTrackGeographicMapCellPositionFactoryInitVisitor(GeographicMapCellPositionFactoryInitVisitorInterface):

            def _init_fields(self):
                if "startLineId" not in vars(self): self.startLineId = 0
                if "finishLineId" not in vars(self): self.finishLineId = 0
                if "pathFindingInfoFactory" not in vars(self): self.pathFindingInfoFactory = None
                if "geographicMapInterface" not in vars(self): self.geographicMapInterface = None
                if "pathFindingInfo" not in vars(self): self.pathFindingInfo = None
                if "mapArray" not in vars(self): self.mapArray = None
            

            @java_hints(pathFindingInfoFactory="BasePathFindingInfoFactory", geographicMapInterface="BasicGeographicMap", pathFindingInfo="PathFindingInfo", mapArray="list[list[int]]")
            def __init__(self, pathFindingInfoFactory, geographicMapInterface, pathFindingInfo, mapArray):
                from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
                from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellTypeFactory import GeographicMapCellTypeFactory
                from ab.org.allbinary.media.graphics.geography.pathfinding.PathFindingInfo import PathFindingInfo
                RaceTrackGeographicMapCellPositionFactoryInitVisitor._init_fields(self)
                self.pathFindingInfoFactory = pathFindingInfoFactory
                self.geographicMapInterface = geographicMapInterface
                self.pathFindingInfo = pathFindingInfo
                self.mapArray = mapArray
                raceTrackGeographicMapCellTypeFactory = geographicMapInterface.getGeographicMapCellTypeFactory()
                self.startLineId = raceTrackGeographicMapCellTypeFactory.getStartType()
                self.finishLineId = raceTrackGeographicMapCellTypeFactory.getEndType()
            

            # throws Exception
            @java_hints(tiledLayer="AllBinaryTiledLayer", cellPosition="GeographicMapCellPosition")
            def visit(self, tiledLayer, cellPosition):
                from ab.org.allbinary.media.graphics.geography.map.racetrack.RaceTrackRoadsGeographicMapCellHistoryFactory import RaceTrackRoadsGeographicMapCellHistoryFactory
                from ab.org.allbinary.game.layer.AllBinaryTiledLayer import AllBinaryTiledLayer
                from ab.org.allbinary.logic.string.StringMaker import StringMaker
                from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
                from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellTypeFactory import GeographicMapCellTypeFactory
                from ab.org.allbinary.string.CommonSeps import CommonSeps
                row = cellPosition.getRow()
                column = cellPosition.getColumn()
                try:
                    cellTypeId = self.mapArray[row][column]
                    geographicCellType = self.geographicMapInterface.getCellTypeFromMapCellTypeInt(cellTypeId)
                    if geographicCellType == self.startLineId:
                        self.pathFindingInfoFactory.addStartPathFindingNode(self.pathFindingInfo, cellPosition)
                    if geographicCellType == self.finishLineId:
                        if geographicCellType == self.startLineId:
                            self.pathFindingInfoFactory.addEndPathFindingNode(self.pathFindingInfo, self.geographicMapInterface.getGeographicMapCellPositionFactoryInterface().getInstance(self.geographicMapInterface, cellPosition.getColumn(), cellPosition.getRow(), tiledLayer.getColumns(), tiledLayer.getRows(), tiledLayer.getCellWidth(), tiledLayer.getCellHeight()))
                        else:
                            self.pathFindingInfoFactory.addEndPathFindingNode(self.pathFindingInfo, cellPosition)
                    raceTrackGeographicMapCellTypeFactory = self.geographicMapInterface.getGeographicMapCellTypeFactory()
                    geographicMapCellTypeFactory = GeographicMapCellTypeFactory.getInstance()
                    if raceTrackGeographicMapCellTypeFactory.isPath(geographicMapCellTypeFactory.get(geographicCellType)):
                        RaceTrackRoadsGeographicMapCellHistoryFactory.getInstance().track(cellPosition)
                    else:
                        pass
                except Exception as e:
                    commonSeps = CommonSeps.getInstance()
                    self.pathFindingInfoFactory.logUtil.put(unicode(StringMaker().append(commonSeps.BRACKET_OPEN).appendint(row).append(commonSeps.BRACKET_CLOSE).append(commonSeps.BRACKET_OPEN).appendint(column).append("] in [").appendint(len(self.mapArray)).append(commonSeps.BRACKET_CLOSE).append(commonSeps.BRACKET_OPEN).appendint(len(self.mapArray[0])).append(commonSeps.BRACKET_CLOSE)), self, "visit", e)
                    raise e
        geographicMapInterface.getGeographicMapCellPositionFactory().visit(java_new_inner(self, RaceTrackGeographicMapCellPositionFactoryInitVisitor, self, geographicMapInterface, pathFindingInfo, mapArray))
    

    # throws Exception
    @java_hints(pathFindingInfo="PathFindingInfo", startGeographicMapCellPosition="GeographicMapCellPosition")
    def addStartPathFindingNode(self, pathFindingInfo, startGeographicMapCellPosition):
        from ab.org.allbinary.logic.NullUtil import NullUtil
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        from ab.org.allbinary.media.graphics.geography.pathfinding.PathFindingInfo import PathFindingInfo
        from ab.org.allbinary.media.graphics.geography.pathfinding.PathFindingNode import PathFindingNode
        pathFindingInfo.addStartPathFindingNode(PathFindingNode(NullUtil.getInstance().NULL_OBJECT, startGeographicMapCellPosition))
    

    # throws Exception
    @java_hints(pathFindingInfo="PathFindingInfo", endGeographicMapCellPosition="GeographicMapCellPosition")
    def addEndPathFindingNode(self, pathFindingInfo, endGeographicMapCellPosition):
        from ab.org.allbinary.logic.NullUtil import NullUtil
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        from ab.org.allbinary.media.graphics.geography.pathfinding.PathFindingInfo import PathFindingInfo
        from ab.org.allbinary.media.graphics.geography.pathfinding.PathFindingNode import PathFindingNode
        pathFindingInfo.addEndPathFindingNode(PathFindingNode(NullUtil.getInstance().NULL_OBJECT, endGeographicMapCellPosition))
    

    # throws Exception
    @java_hints(geographicMapInterface="BasicGeographicMap", graphArray="list[list[int]]")
    def getInstancePathFindingInfo(self, geographicMapInterface, graphArray):
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
        from ab.org.allbinary.media.graphics.geography.pathfinding.PathFindingInfo import PathFindingInfo
        raise RuntimeError()
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.game.layer.AllBinaryTiledLayer import AllBinaryTiledLayer
# from org.allbinary.logic.NullUtil import NullUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
# from org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
# from org.allbinary.media.graphics.geography.map.GeographicMapCellTypeFactory import GeographicMapCellTypeFactory
# from org.allbinary.media.graphics.geography.pathfinding.PathFindingInfo import PathFindingInfo
# from org.allbinary.media.graphics.geography.pathfinding.PathFindingNode import PathFindingNode
# from org.allbinary.string.CommonSeps import CommonSeps


