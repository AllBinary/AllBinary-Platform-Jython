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
# package org.allbinary.media.graphics.geography.pathfinding

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_equals
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.media.graphics.geography.pathfinding.GeographicPathFinderBase import GeographicPathFinderBase


@java_inherited_overloads
class PathFinder(GeographicPathFinderBase):
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("basicArrayListUtil", None)
        vars(self).setdefault("mathUtil", None)
        vars(self).setdefault("openPriorityQueue", None)
        vars(self).setdefault("closedSet", None)
        vars(self).setdefault("geographicMapInterface", None)
        vars(self).setdefault("costArray", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.NullUtil import NullUtil
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.logic.math.MathUtil import MathUtil
        from ab.org.allbinary.util.ABHashSet import ABHashSet
        from ab.org.allbinary.util.ABPriorityQueue import ABPriorityQueue
        from ab.org.allbinary.util.BasicArrayListUtil import BasicArrayListUtil
        self.logUtil = LogUtil.getInstance()
        self.basicArrayListUtil = BasicArrayListUtil.getInstance()
        self.mathUtil = MathUtil.getInstance()
        self.openPriorityQueue = ABPriorityQueue()
        self.closedSet = ABHashSet()
        self.geographicMapInterface = NullUtil.getInstance().NULL_OBJECT
        self.costArray = PathFindingNodeCost.NULL_PATH_FINDING_NODE_COST_ARRAY_ARRAY

    def __init__(self):
        PathFinder._java_defaults(self)
        super(PathFinder, self).__init__()
        PathFinder._init_fields(self)
    

    # throws Exception
    @java_hints(geographicMapInterface="BasicGeographicMap")
    def init(self, geographicMapInterface):
        from ab.org.allbinary.media.graphics.geography.pathfinding.PathFindingNodeCost import PathFindingNodeCost
        from ab.org.allbinary.media.graphics.geography.pathfinding.PathFindingNodeCostInfo import PathFindingNodeCostInfo
        from ab.org.allbinary.game.layer.AllBinaryTiledLayer import AllBinaryTiledLayer
        from ab.org.allbinary.logic.NullUtil import NullUtil
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMapCellPositionFactory import BasicGeographicMapCellPositionFactory
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellType import GeographicMapCellType
        from ab.org.allbinary.media.graphics.geography.map.racetrack.RaceTrackGeographicMapCellType import RaceTrackGeographicMapCellType
        self.geographicMapInterface = geographicMapInterface
        tiledLayer = geographicMapInterface.getAllBinaryTiledLayer()
        self.costArray = (lambda _jd1, _jd2: [[None] * _jd2 for _ in range(_jd1)])(tiledLayer.getColumns(), tiledLayer.getRows())
        basicGeographicMapCellPositionFactory = geographicMapInterface.getGeographicMapCellPositionFactory()
        node = None
        sizeX = len(self.costArray)
        sizeY = len(self.costArray[0])
        for column in range(0, sizeX):
            for row in range(0, sizeY):
                geographicMapCellType = geographicMapInterface.getCellTypeAt(basicGeographicMapCellPositionFactory.getAt(column, row))
                raceTrackGeographicMapCellType = geographicMapCellType
                node = PathFindingNodeCost(NullUtil.getInstance().NULL_OBJECT, basicGeographicMapCellPositionFactory.getAt(column, row), PathFindingNodeCostInfo(int(raceTrackGeographicMapCellType.getTravelCost()), -1))
                self.costArray[column][row] = node
    

    @java_hints(startPathFindingNodeList="BasicArrayList", endPathFindingNodeList="BasicArrayList", totalPaths="int")
    def searchTotalPath(self, startPathFindingNodeList, endPathFindingNodeList, totalPaths):
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        try:
            return self.search(startPathFindingNodeList.get(0), endPathFindingNodeList.get(0))
        except Exception as e:
            commonStrings = CommonStrings.getInstance()
            self.logUtil.put(commonStrings.EXCEPTION, self, "search", e)
            return self.basicArrayListUtil.getImmutableInstance()
    

    # throws Exception
    @java_hints(startPathFindingNodeList="BasicArrayList", endPathFindingNodeList="BasicArrayList", totalPaths="int", multipassState="MultipassState")
    def searchTotalPathN(self, startPathFindingNodeList, endPathFindingNodeList, totalPaths, multipassState):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        if multipassState.step == 0:
            multipassState.step = multipassState.step + 1 if multipassState.step != 2147483647 else -2147483648
        elif multipassState.step == 1:
            self.searchStart(startPathFindingNodeList.get(0), endPathFindingNodeList.get(0), multipassState)
        elif multipassState.step == 2:
            return self.searchN(startPathFindingNodeList.get(0), endPathFindingNodeList.get(0), multipassState)
        return self.basicArrayListUtil.getImmutableInstance()
    

    # throws Exception
    @java_hints(startPathFindingNode="PathFindingNode", endPathFindingNode="PathFindingNode")
    def search(self, startPathFindingNode, endPathFindingNode):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        list_ = self.findPath(startPathFindingNode.geographicMapCellPosition, endPathFindingNode.geographicMapCellPosition)
        pathList = BasicArrayListD()
        pathList.add(list_)
        return pathList
    

    # throws Exception
    @java_hints(startPathFindingNode="PathFindingNode", endPathFindingNode="PathFindingNode", multipassState="MultipassState")
    def searchStart(self, startPathFindingNode, endPathFindingNode, multipassState):
        self.findPathStart(startPathFindingNode.geographicMapCellPosition, endPathFindingNode.geographicMapCellPosition, multipassState)
    

    # throws Exception
    @java_hints(startPathFindingNode="PathFindingNode", endPathFindingNode="PathFindingNode", multipassState="MultipassState")
    def searchN(self, startPathFindingNode, endPathFindingNode, multipassState):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        list_ = self.findPathEnd(startPathFindingNode.geographicMapCellPosition, endPathFindingNode.geographicMapCellPosition, multipassState)
        if list_ is None:
            return self.basicArrayListUtil.getImmutableInstance()
        pathList = BasicArrayListD()
        pathList.add(list_)
        multipassState.iteration = 0
        multipassState.step = 0
        return pathList
    

    # throws Exception
    @java_hints(start="GeographicMapCellPosition", target="GeographicMapCellPosition")
    def findPath(self, start, target):
        from ab.org.allbinary.game.layer.AllBinaryTiledLayer import AllBinaryTiledLayer
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMapCellPositionFactory import BasicGeographicMapCellPositionFactory
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        self.openPriorityQueue.clear()
        self.closedSet.clear()
        discoveryCalculation = 0
        node = None
        targetColumn = target.getColumn()
        targetRow = target.getRow()
        sizeX = len(self.costArray)
        sizeY = len(self.costArray[0])
        for column in range(0, sizeX):
            for row in range(0, sizeY):
                discoveryCalculation = int(self.mathUtil.abs((_jw if [_jw for _jw in (column - targetColumn,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))) + self.mathUtil.abs((_jw if [_jw for _jw in (row - targetRow,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
                node = self.costArray[column][row]
                node.pathFindingNodeCostInfoP.totalCostP = 0
                node.pathFindingNodeCostInfoP.costToEndP = discoveryCalculation
        startNode = self.costArray[start.getColumn()][start.getRow()]
        self.openPriorityQueue.add(startNode)
        geographicMapInterface = self.geographicMapInterface
        basicGeographicMapCellPositionFactory = geographicMapInterface.getGeographicMapCellPositionFactory()
        allBinaryTiledLayer = geographicMapInterface.getAllBinaryTiledLayer()
        targetNode = self.costArray[target.getColumn()][target.getRow()]
        current = None
        _jdoN70169 = True
        while _jdoN70169 or (not (java_predicate(self.openPriorityQueue, "isEmpty"))):
            _jdoN70169 = False
            current = self.openPriorityQueue.poll()
            self.closedSet.add(current)
            if java_equals(current, targetNode):
                return self.extractPath(start, current)
            neighbor = None
            neighborInfo = None
            calculatedCost = 0
            column = current.geographicMapCellPosition.getColumn() - 1
            while column < current.geographicMapCellPosition.getColumn() + 2:
                row = current.geographicMapCellPosition.getRow() - 1
                while row < current.geographicMapCellPosition.getRow() + 2:
                    if column > 0 and row > 0 and column < allBinaryTiledLayer.getColumns() and row < allBinaryTiledLayer.getRows() and geographicMapInterface.isOnMap(basicGeographicMapCellPositionFactory.getAt(column, row)):
                        neighbor = self.costArray[column][row]
                        if self.closedSet.contains(neighbor):
                            row += 1; continue
                        neighborInfo = neighbor.pathFindingNodeCostInfoP
                        calculatedCost = (_jw if [_jw for _jw in (neighborInfo.costToEndP + neighborInfo.costFromStartP + current.pathFindingNodeCostInfoP.totalCostP,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x8000000000000000) & 0xFFFFFFFFFFFFFFFF) - 0x8000000000000000)
                        if calculatedCost < neighborInfo.totalCostP or not (self.openPriorityQueue.contains(neighbor)):
                            neighborInfo.totalCostP = calculatedCost
                            neighbor.parent = current
                            if not (self.openPriorityQueue.contains(neighbor)):
                                if geographicMapInterface.isOfFourDirections(current.geographicMapCellPosition, neighbor.geographicMapCellPosition):
                                    self.openPriorityQueue.add(neighbor)
                    row += 1
                column += 1
        raise RuntimeError()
    

    # throws Exception
    @java_hints(start="GeographicMapCellPosition", target="GeographicMapCellPosition", multipassState="MultipassState")
    def findPathStart(self, start, target, multipassState):
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        self.openPriorityQueue.clear()
        self.closedSet.clear()
        discoveryCalculation = 0
        node = None
        targetColumn = target.getColumn()
        targetRow = target.getRow()
        sizeX = len(self.costArray)
        sizeY = len(self.costArray[0])
        for column in range(0, sizeX):
            for row in range(0, sizeY):
                discoveryCalculation = int(self.mathUtil.abs((_jw if [_jw for _jw in (column - targetColumn,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))) + self.mathUtil.abs((_jw if [_jw for _jw in (row - targetRow,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
                node = self.costArray[column][row]
                node.pathFindingNodeCostInfoP.totalCostP = 0
                node.pathFindingNodeCostInfoP.costToEndP = discoveryCalculation
        startNode = self.costArray[start.getColumn()][start.getRow()]
        self.openPriorityQueue.add(startNode)
        multipassState.step = multipassState.step + 1 if multipassState.step != 2147483647 else -2147483648
    

    # throws Exception
    @java_hints(start="GeographicMapCellPosition", target="GeographicMapCellPosition", multipassState="MultipassState")
    def findPathEnd(self, start, target, multipassState):
        from ab.org.allbinary.game.layer.AllBinaryTiledLayer import AllBinaryTiledLayer
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMapCellPositionFactory import BasicGeographicMapCellPositionFactory
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        geographicMapInterface = self.geographicMapInterface
        basicGeographicMapCellPositionFactory = geographicMapInterface.getGeographicMapCellPositionFactory()
        allBinaryTiledLayer = geographicMapInterface.getAllBinaryTiledLayer()
        targetNode = self.costArray[target.getColumn()][target.getRow()]
        current = None
        total = 0
        _jdoN72715 = True
        while _jdoN72715 or (not (java_predicate(self.openPriorityQueue, "isEmpty"))):
            _jdoN72715 = False
            current = self.openPriorityQueue.poll()
            self.closedSet.add(current)
            if java_equals(current, targetNode):
                return self.extractPath(start, current)
            neighbor = None
            neighborInfo = None
            calculatedCost = 0
            column = current.geographicMapCellPosition.getColumn() - 1
            while column < current.geographicMapCellPosition.getColumn() + 2:
                row = current.geographicMapCellPosition.getRow() - 1
                while row < current.geographicMapCellPosition.getRow() + 2:
                    if column > 0 and row > 0 and column < allBinaryTiledLayer.getColumns() and row < allBinaryTiledLayer.getRows() and geographicMapInterface.isOnMap(basicGeographicMapCellPositionFactory.getAt(column, row)):
                        neighbor = self.costArray[column][row]
                        if self.closedSet.contains(neighbor):
                            row += 1; continue
                        neighborInfo = neighbor.pathFindingNodeCostInfoP
                        calculatedCost = (_jw if [_jw for _jw in (neighborInfo.costToEndP + neighborInfo.costFromStartP + current.pathFindingNodeCostInfoP.totalCostP,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x8000000000000000) & 0xFFFFFFFFFFFFFFFF) - 0x8000000000000000)
                        if calculatedCost < neighborInfo.totalCostP or not (self.openPriorityQueue.contains(neighbor)):
                            neighborInfo.totalCostP = calculatedCost
                            neighbor.parent = current
                            if not (self.openPriorityQueue.contains(neighbor)):
                                if geographicMapInterface.isOfFourDirections(current.geographicMapCellPosition, neighbor.geographicMapCellPosition):
                                    self.openPriorityQueue.add(neighbor)
                    row += 1
                column += 1
            total = total + 1 if total != 2147483647 else -2147483648
            if total > 10:
                return self.basicArrayListUtil.getImmutableInstance()
        raise RuntimeError()
    

    @java_hints(start="GeographicMapCellPosition", current="PathFindingNodeCost")
    def extractPath(self, start, current):
        from ab.org.allbinary.logic.NullUtil import NullUtil
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        path = BasicArrayListD()
        while current.parent is not NullUtil.getInstance().NULL_OBJECT:
            path.add(current.geographicMapCellPosition)
            current = current.parent
        path.add(start)
        self.basicArrayListUtil.reverse(path)
        return path
# from org.allbinary.game.layer.AllBinaryTiledLayer import AllBinaryTiledLayer
# from org.allbinary.logic.NullUtil import NullUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.math.MathUtil import MathUtil
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
# from org.allbinary.media.graphics.geography.map.BasicGeographicMapCellPositionFactory import BasicGeographicMapCellPositionFactory
# from org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
# from org.allbinary.media.graphics.geography.map.GeographicMapCellType import GeographicMapCellType
# from org.allbinary.media.graphics.geography.map.racetrack.RaceTrackGeographicMapCellType import RaceTrackGeographicMapCellType
# from org.allbinary.util.ABHashSet import ABHashSet
# from org.allbinary.util.ABPriorityQueue import ABPriorityQueue
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.util.BasicArrayListUtil import BasicArrayListUtil
from ab.org.allbinary.media.graphics.geography.pathfinding.PathFindingNodeCost import PathFindingNodeCost


