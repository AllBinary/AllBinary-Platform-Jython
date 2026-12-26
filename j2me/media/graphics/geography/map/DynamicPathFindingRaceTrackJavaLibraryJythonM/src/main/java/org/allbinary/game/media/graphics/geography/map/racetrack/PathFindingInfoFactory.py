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
# package org.allbinary.game.media.graphics.geography.map.racetrack

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.media.graphics.geography.map.racetrack.BasePathFindingInfoFactory import BasePathFindingInfoFactory


@java_inherited_overloads
class PathFindingInfoFactory(BasePathFindingInfoFactory):
    instance = None
    def _java_defaults(self):
        vars(self).setdefault("MAX_DIRECTIONS", 0)
        vars(self).setdefault("pathFindingInfo", None)
        vars(self).setdefault("basicGeographicMapGraph", None)
        vars(self).setdefault("basicGeographicMapPathFinder", None)
        vars(self).setdefault("pathFinderGraphVisitorFactoryInterface", None)

    def _init_fields(self):
        self.MAX_DIRECTIONS = 4
        if "pathFindingInfo" not in vars(self): self.pathFindingInfo = None
        if "basicGeographicMapGraph" not in vars(self): self.basicGeographicMapGraph = None
        if "basicGeographicMapPathFinder" not in vars(self): self.basicGeographicMapPathFinder = None
        if "pathFinderGraphVisitorFactoryInterface" not in vars(self): self.pathFinderGraphVisitorFactoryInterface = None
    

    @staticmethod
    def getInstance():
        return PathFindingInfoFactory.instance
    

    @staticmethod
    @java_hints(max="int")
    def initMax(max):
        from ab.org.allbinary.game.media.graphics.geography.map.racetrack.SimplePathFinderGraphVisitorFactory import SimplePathFinderGraphVisitorFactory
        PathFindingInfoFactory.instance = PathFindingInfoFactory(SimplePathFinderGraphVisitorFactory(1, 1, 2147483647), max)
    

    @java_hints(pathFinderGraphVisitorFactoryInterface="PathFinderGraphVisitorFactoryBase", max="int")
    def __init__(self, pathFinderGraphVisitorFactoryInterface, max):
        PathFindingInfoFactory._java_defaults(self)
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        from ab.org.allbinary.media.graphics.geography.pathfinding.BasicGeographicMapGraph import BasicGeographicMapGraph
        from ab.org.allbinary.media.graphics.geography.pathfinding.BasicGeographicMapPathFinder import BasicGeographicMapPathFinder
        from ab.org.allbinary.media.graphics.geography.pathfinding.PathFinderGraphVisitorFactoryBase import PathFinderGraphVisitorFactoryBase
        from ab.org.allbinary.media.graphics.geography.pathfinding.PathFindingInfo import PathFindingInfo
        from ab.org.allbinary.media.graphics.geography.pathfinding.PathFindingNodeCostInfoFactory import PathFindingNodeCostInfoFactory
        from ab.org.allbinary.util.BasicArrayListS import BasicArrayListS
        super(PathFindingInfoFactory, self).__init__()
        PathFindingInfoFactory._init_fields(self)
        commonStrings = CommonStrings.getInstance()
        PreLogUtil.put("Using Dynamic Path Finding", self, commonStrings.GET_INSTANCE)
        self.basicGeographicMapPathFinder = BasicGeographicMapPathFinder(max)
        self.pathFindingInfo = PathFindingInfo(PathFindingNodeCostInfoFactory(max), BasicArrayListS(1), BasicArrayListS(1))
        self.basicGeographicMapGraph = BasicGeographicMapGraph(self.pathFindingInfo.getPathFindingNodeCostInfoFactoryInterface())
        self.pathFinderGraphVisitorFactoryInterface = pathFinderGraphVisitorFactoryInterface
    

    # throws Exception
    @java_hints(geographicMapInterface="BasicGeographicMap", mapArray="list[list[int]]")
    def getInstancePathFindingInfo(self, geographicMapInterface, mapArray):
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
        from ab.org.allbinary.media.graphics.geography.map.racetrack.RaceTrackRoadsGeographicMapCellHistoryFactory import RaceTrackRoadsGeographicMapCellHistoryFactory
        from ab.org.allbinary.media.graphics.geography.pathfinding.PathFindingInfo import PathFindingInfo
        from ab.org.allbinary.util.BasicArrayListS import BasicArrayListS
        pathFindingInfo = PathFindingInfo(self.pathFindingInfo.getPathFindingNodeCostInfoFactoryInterface(), BasicArrayListS(1), BasicArrayListS(1))
        RaceTrackRoadsGeographicMapCellHistoryFactory.getInstance().init()
        self.init(geographicMapInterface, pathFindingInfo, mapArray)
        self.basicGeographicMapPathFinder.init(geographicMapInterface, self.basicGeographicMapGraph, self.pathFinderGraphVisitorFactoryInterface.getInstance(geographicMapInterface))
        pathFindingInfo.setPathFinder(self.basicGeographicMapPathFinder)
        return pathFindingInfo
    

    # throws Exception
    @java_hints(geographicMapInterface="BasicGeographicMap", pathFindingInfo="PathFindingInfo", mapArray="list[list[int]]")
    def init(self, geographicMapInterface, pathFindingInfo, mapArray):
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
        from ab.org.allbinary.media.graphics.geography.pathfinding.PathFindingInfo import PathFindingInfo
        java_super_call(super(PathFindingInfoFactory, self), "init", geographicMapInterface, pathFindingInfo, mapArray)
        self.buildPathFindingNodes(geographicMapInterface, pathFindingInfo, mapArray)
    

    # throws Exception
    @java_hints(geographicMapInterface="BasicGeographicMap", pathFindingInfo="PathFindingInfo", mapArray="list[list[int]]", cellPosition="GeographicMapCellPosition")
    def buildPathFindingNodesForCellPosition(self, geographicMapInterface, pathFindingInfo, mapArray, cellPosition):
        from ab.org.allbinary.game.layer.AllBinaryTiledLayer import AllBinaryTiledLayer
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMapCellPositionFactory import BasicGeographicMapCellPositionFactory
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMapUtil import BasicGeographicMapUtil
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellType import GeographicMapCellType
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellTypeFactory import GeographicMapCellTypeFactory
        from ab.org.allbinary.media.graphics.geography.map.racetrack.RaceTrackGeographicMapCellType import RaceTrackGeographicMapCellType
        from ab.org.allbinary.media.graphics.geography.pathfinding.PathFindingNodeCostInfoFactoryBase import PathFindingNodeCostInfoFactoryBase
        from ab.org.allbinary.media.graphics.geography.pathfinding.PathFindingInfo import PathFindingInfo
        geographicMapCellPositionFactory = geographicMapInterface.getGeographicMapCellPositionFactory()
        cellTypeId = mapArray[cellPosition.getRow()][cellPosition.getColumn()]
        geographicMapCellType = GeographicMapCellTypeFactory.getInstance().get(geographicMapInterface.getCellTypeFromMapCellTypeInt(cellTypeId))
        raceTrackGeographicMapCellType = geographicMapCellType
        allBinaryTiledLayer = geographicMapInterface.getAllBinaryTiledLayer()
        pathFindingNodeCostInfoFactoryInterface = pathFindingInfo.getPathFindingNodeCostInfoFactoryInterface()
        basicGeographicMapUtil = BasicGeographicMapUtil.getInstance()
        row = 0
        column = 0
        goingToGeographicMapCellPosition = None
        costFromStart = 0
        costToEnd = 0
        for index in range(0, self.MAX_DIRECTIONS):
            row = basicGeographicMapUtil.getBorderingRow(index, cellPosition)
            column = basicGeographicMapUtil.getBorderingColumn(index, cellPosition)
            if row < allBinaryTiledLayer.getRows() and column < allBinaryTiledLayer.getColumns() and row >= 0 and column >= 0:
                goingToGeographicMapCellPosition = geographicMapCellPositionFactory.getAt(column, row)
                costFromStart = raceTrackGeographicMapCellType.getTravelCost()
                costToEnd = costFromStart
                pathFindingNodeCostInfoFactoryInterface.create(geographicMapInterface, goingToGeographicMapCellPosition, cellPosition, costFromStart, costToEnd)
    

    # throws Exception
    @java_hints(geographicMapInterface="BasicGeographicMap", pathFindingInfo="PathFindingInfo", mapArray="list[list[int]]")
    def buildPathFindingNodes(self, geographicMapInterface, pathFindingInfo, mapArray):
        from ab.org.allbinary.game.layer.AllBinaryTiledLayer import AllBinaryTiledLayer
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMapCellPositionFactory import BasicGeographicMapCellPositionFactory
        from ab.org.allbinary.media.graphics.geography.pathfinding.PathFindingInfo import PathFindingInfo
        geographicMapCellPositionFactory = geographicMapInterface.getGeographicMapCellPositionFactory()
        allBinaryTiledLayer = geographicMapInterface.getAllBinaryTiledLayer()
        totalColumns = allBinaryTiledLayer.getColumns()
        totalRows = allBinaryTiledLayer.getRows()
        for column in range(0, totalColumns):
            for row in range(0, totalRows):
                self.buildPathFindingNodesForCellPosition(geographicMapInterface, pathFindingInfo, mapArray, geographicMapCellPositionFactory.getAt(column, row))
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
# from org.allbinary.game.layer.AllBinaryTiledLayer import AllBinaryTiledLayer
# from org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
# from org.allbinary.media.graphics.geography.map.BasicGeographicMapCellPositionFactory import BasicGeographicMapCellPositionFactory
# from org.allbinary.media.graphics.geography.map.BasicGeographicMapUtil import BasicGeographicMapUtil
# from org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
# from org.allbinary.media.graphics.geography.map.GeographicMapCellType import GeographicMapCellType
# from org.allbinary.media.graphics.geography.map.GeographicMapCellTypeFactory import GeographicMapCellTypeFactory
# from org.allbinary.media.graphics.geography.map.racetrack.RaceTrackGeographicMapCellType import RaceTrackGeographicMapCellType
# from org.allbinary.media.graphics.geography.map.racetrack.RaceTrackRoadsGeographicMapCellHistoryFactory import RaceTrackRoadsGeographicMapCellHistoryFactory
# from org.allbinary.media.graphics.geography.pathfinding.PathFindingNodeCostInfoFactoryBase import PathFindingNodeCostInfoFactoryBase
# from org.allbinary.media.graphics.geography.pathfinding.BasicGeographicMapGraph import BasicGeographicMapGraph
# from org.allbinary.media.graphics.geography.pathfinding.BasicGeographicMapPathFinder import BasicGeographicMapPathFinder
# from org.allbinary.media.graphics.geography.pathfinding.PathFinderGraphVisitorFactoryBase import PathFinderGraphVisitorFactoryBase
# from org.allbinary.media.graphics.geography.pathfinding.PathFindingInfo import PathFindingInfo
# from org.allbinary.media.graphics.geography.pathfinding.PathFindingNodeCostInfoFactory import PathFindingNodeCostInfoFactory
# from org.allbinary.util.BasicArrayListS import BasicArrayListS


