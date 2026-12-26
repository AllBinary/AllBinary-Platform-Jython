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

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_index_of, java_trim, java_new_string, java_string_call, java_parse_int
from ab.org.allbinary.game.media.graphics.geography.map.racetrack.BasePathFinderGraphVisitor import BasePathFinderGraphVisitor


@java_inherited_overloads
class PathFinderGraphHackVisitor(BasePathFinderGraphVisitor):
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
    

    @java_hints(geographicMapInterface="BasicGeographicMap", edgeMinimum="int", minPathWeight="int", maxPathWeight="int")
    def __init__(self, geographicMapInterface, edgeMinimum, minPathWeight, maxPathWeight):
        PathFinderGraphHackVisitor._java_defaults(self)
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
        super(PathFinderGraphHackVisitor, self).__init__(geographicMapInterface, edgeMinimum, minPathWeight, maxPathWeight)
        PathFinderGraphHackVisitor._init_fields(self)
    

    # throws Exception
    @java_hints(graph="SimpleWeightedGraph", startPathFindingNodeList="BasicArrayList", endPathFindingNodeList="BasicArrayList")
    def visit(self, graph, startPathFindingNodeList, endPathFindingNodeList):
        from ab.org.jgrapht.graph.SimpleWeightedGraph import SimpleWeightedGraph
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        self.fixStart(graph, startPathFindingNodeList)
        self.fixEnd(graph, endPathFindingNodeList)
        self.fixOverPassEdges(graph)
    

    # throws Exception
    @java_hints(graph="SimpleWeightedGraph[CellPosition, DefaultWeightedEdge]", startPathFindingNodeList="BasicArrayList")
    def fixStart(self, graph, startPathFindingNodeList):
        from ab.org.jgrapht.graph.DefaultWeightedEdge import DefaultWeightedEdge
        from ab.org.jgrapht.graph.SimpleWeightedGraph import SimpleWeightedGraph
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.game.layer.AllBinaryTiledLayer import AllBinaryTiledLayer
        from ab.org.allbinary.graphics.CellPosition import CellPosition
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMapCellPositionFactory import BasicGeographicMapCellPositionFactory
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        from ab.org.allbinary.media.graphics.geography.pathfinding.PathFindingNode import PathFindingNode
        geographicMapCellPositionFactory = self.geographicMapInterface.getGeographicMapCellPositionFactory()
        tiledLayer = self.geographicMapInterface.getAllBinaryTiledLayer()
        for index in range((_jw if [_jw for _jw in (startPathFindingNodeList.size() - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), 0 - 1, -1):
            startPathFindingNode = startPathFindingNodeList.get(index)
            geographicMapCellPosition = startPathFindingNode.geographicMapCellPosition
            column = geographicMapCellPosition.getColumn()
            row = geographicMapCellPosition.getRow()
            nextRow = (_jw if [_jw for _jw in (row + 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
            if tiledLayer.isOnTileLayer(column, nextRow):
                geographicMapCellPositionNeighbor = geographicMapCellPositionFactory.getAt(column, nextRow)
                graph.removeEdge(geographicMapCellPosition, geographicMapCellPositionNeighbor)
    

    # throws Exception
    @java_hints(graph="SimpleWeightedGraph[CellPosition, DefaultWeightedEdge]", endPathFindingNodeList="BasicArrayList")
    def fixEnd(self, graph, endPathFindingNodeList):
        from ab.org.jgrapht.graph.DefaultWeightedEdge import DefaultWeightedEdge
        from ab.org.jgrapht.graph.SimpleWeightedGraph import SimpleWeightedGraph
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.game.layer.AllBinaryTiledLayer import AllBinaryTiledLayer
        from ab.org.allbinary.graphics.CellPosition import CellPosition
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMapCellPositionFactory import BasicGeographicMapCellPositionFactory
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        from ab.org.allbinary.media.graphics.geography.pathfinding.PathFindingNode import PathFindingNode
        geographicMapCellPositionFactory = self.geographicMapInterface.getGeographicMapCellPositionFactory()
        tiledLayer = self.geographicMapInterface.getAllBinaryTiledLayer()
        for index in range((_jw if [_jw for _jw in (endPathFindingNodeList.size() - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), 0 - 1, -1):
            endPathFindingNode = endPathFindingNodeList.get(index)
            geographicMapCellPosition = endPathFindingNode.geographicMapCellPosition
            graph.addVertex(geographicMapCellPosition)
            column = geographicMapCellPosition.getColumn()
            row = geographicMapCellPosition.getRow()
            nextRow = (_jw if [_jw for _jw in (row + 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
            if tiledLayer.isOnTileLayer(column, nextRow):
                geographicMapCellPositionNeighbor = geographicMapCellPositionFactory.getAt(column, nextRow)
                graph.addEdge(geographicMapCellPosition, geographicMapCellPositionNeighbor)
    

    # throws Exception
    @java_hints(graph="SimpleWeightedGraph[CellPosition, DefaultWeightedEdge]")
    def fixOverPassEdges(self, graph):
        from ab.org.jgrapht.graph.DefaultWeightedEdge import DefaultWeightedEdge
        from ab.org.jgrapht.graph.SimpleWeightedGraph import SimpleWeightedGraph
        from ab.org.allbinary.graphics.CellPosition import CellPosition
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMapCellPositionFactory import BasicGeographicMapCellPositionFactory
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        from ab.org.allbinary.media.graphics.geography.map.racetrack.RaceTrackGeographicMap import RaceTrackGeographicMap
        geographicMapCellPositionFactory = self.geographicMapInterface.getGeographicMapCellPositionFactory()
        raceTrackGeographicMap = self.geographicMapInterface
        CellPositionArray = raceTrackGeographicMap.getRaceTrackData().getOverPassGeographicMapCellPositionArray()
        for index in range((_jw if [_jw for _jw in (len(CellPositionArray) - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), 0 - 1, -1):
            overPassGeographicMapCellPosition = CellPositionArray[index]
            self.logUtil.putF("Fixing Over Pass: " + java_str(overPassGeographicMapCellPosition.getColumn()) + ", " + java_str(overPassGeographicMapCellPosition.getRow()), self, "fixOverPassEdges")
            underPassGeographicMapCellPosition = geographicMapCellPositionFactory.getAt(overPassGeographicMapCellPosition.getColumn(), overPassGeographicMapCellPosition.getRow())
            rightUnderPassGeographicMapCellPosition = geographicMapCellPositionFactory.getAt(overPassGeographicMapCellPosition.getColumn() + 1, overPassGeographicMapCellPosition.getRow())
            leftUnderPassGeographicMapCellPosition = geographicMapCellPositionFactory.getAt(overPassGeographicMapCellPosition.getColumn() - 1, overPassGeographicMapCellPosition.getRow())
            graph.removeEdge(underPassGeographicMapCellPosition, rightUnderPassGeographicMapCellPosition)
            graph.removeEdge(underPassGeographicMapCellPosition, leftUnderPassGeographicMapCellPosition)
            graph.addVertex(overPassGeographicMapCellPosition)
            graph.addEdge(overPassGeographicMapCellPosition, rightUnderPassGeographicMapCellPosition)
            graph.addEdge(overPassGeographicMapCellPosition, leftUnderPassGeographicMapCellPosition)
    

    # throws Exception
    @java_hints(startPathFindingNodeList="BasicArrayList", endPathFindingNodeList="BasicArrayList", pathList="BasicArrayList")
    def fixPath(self, startPathFindingNodeList, endPathFindingNodeList, pathList):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMapUtil import BasicGeographicMapUtil
        from ab.org.allbinary.media.graphics.geography.pathfinding.PathFindingNode import PathFindingNode
        for index in range((_jw if [_jw for _jw in (startPathFindingNodeList.size() - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), 0 - 1, -1):
            endPathFindingNode = endPathFindingNodeList.get(index)
            startPathFindingNode = startPathFindingNodeList.get(index)
            if BasicGeographicMapUtil.getInstance().isSameCellPosition(startPathFindingNode.geographicMapCellPosition, endPathFindingNode.geographicMapCellPosition):
                if pathList.remove(endPathFindingNode.geographicMapCellPosition):
                    pathList.remove(startPathFindingNode.geographicMapCellPosition)
                    pathList.addAt(0, startPathFindingNode.geographicMapCellPosition)
        self.removeOverPassEdges(pathList)
    

    # throws Exception
    @java_hints(pathList="BasicArrayList")
    def removeOverPassEdges(self, pathList):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.graphics.CellPosition import CellPosition
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMapCellPositionFactory import BasicGeographicMapCellPositionFactory
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        from ab.org.allbinary.media.graphics.geography.map.racetrack.RaceTrackGeographicMap import RaceTrackGeographicMap
        geographicMapCellPositionFactory = self.geographicMapInterface.getGeographicMapCellPositionFactory()
        raceTrackGeographicMap = self.geographicMapInterface
        CellPositionArray = raceTrackGeographicMap.getRaceTrackData().getOverPassGeographicMapCellPositionArray()
        for index in range((_jw if [_jw for _jw in (len(CellPositionArray) - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), 0 - 1, -1):
            overPassGeographicMapCellPosition = CellPositionArray[index]
            underPassGeographicMapCellPosition = geographicMapCellPositionFactory.getAt(overPassGeographicMapCellPosition.getColumn(), overPassGeographicMapCellPosition.getRow())
            indexOf = pathList.indexOf(overPassGeographicMapCellPosition)
            if indexOf != -1:
                pathList.set(indexOf, underPassGeographicMapCellPosition)
    

    @java_hints(graphPath="GraphPath")
    def isValid(self, graphPath):
        from ab.org.jgrapht.GraphPath import GraphPath
        if graphPath.getEdgeList().size() > self.edgeMinimum and graphPath.getWeight() < self.maxPathWeight and graphPath.getWeight() > self.minPathWeight:
            return True
        else:
            return False
# from org.jgrapht.GraphPath import GraphPath
# from org.jgrapht.graph.DefaultWeightedEdge import DefaultWeightedEdge
# from org.jgrapht.graph.SimpleWeightedGraph import SimpleWeightedGraph
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.game.layer.AllBinaryTiledLayer import AllBinaryTiledLayer
# from org.allbinary.graphics.CellPosition import CellPosition
# from org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
# from org.allbinary.media.graphics.geography.map.BasicGeographicMapCellPositionFactory import BasicGeographicMapCellPositionFactory
# from org.allbinary.media.graphics.geography.map.BasicGeographicMapUtil import BasicGeographicMapUtil
# from org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
# from org.allbinary.media.graphics.geography.map.racetrack.RaceTrackGeographicMap import RaceTrackGeographicMap
# from org.allbinary.media.graphics.geography.pathfinding.PathFindingNode import PathFindingNode


