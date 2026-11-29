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

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.org.allbinary.game.media.graphics.geography.map.racetrack.BasePathFinderGraphVisitor import BasePathFinderGraphVisitor


@java_inherited_overloads
class PathFinderGraphHackVisitor(BasePathFinderGraphVisitor):
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
    

    def __init__(self, geographicMapInterface, edgeMinimum, minPathWeight, maxPathWeight):
        PathFinderGraphHackVisitor._java_defaults(self)
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
        super(PathFinderGraphHackVisitor, self).__init__(geographicMapInterface, edgeMinimum, minPathWeight, maxPathWeight)
        PathFinderGraphHackVisitor._init_fields(self)
    

    # throws Exception
    def visit(self, graph, startPathFindingNodeList, endPathFindingNodeList):
        from ab.org.jgrapht.graph.SimpleWeightedGraph import SimpleWeightedGraph
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        self.fixStart(graph, startPathFindingNodeList)
        self.fixEnd(graph, endPathFindingNodeList)
        self.fixOverPassEdges(graph)
    

    # throws Exception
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
        for index in range(startPathFindingNodeList.size() - 1, 0 - 1, -1):
            startPathFindingNode = startPathFindingNodeList.get(index)
            geographicMapCellPosition = startPathFindingNode.geographicMapCellPosition
            column = geographicMapCellPosition.getColumn()
            row = geographicMapCellPosition.getRow()
            nextRow = row + 1
            if tiledLayer.isOnTileLayer(column, nextRow):
                geographicMapCellPositionNeighbor = geographicMapCellPositionFactory.getAt(column, nextRow)
                graph.removeEdge(geographicMapCellPosition, geographicMapCellPositionNeighbor)
    

    # throws Exception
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
        for index in range(endPathFindingNodeList.size() - 1, 0 - 1, -1):
            endPathFindingNode = endPathFindingNodeList.get(index)
            geographicMapCellPosition = endPathFindingNode.geographicMapCellPosition
            graph.addVertex(geographicMapCellPosition)
            column = geographicMapCellPosition.getColumn()
            row = geographicMapCellPosition.getRow()
            nextRow = row + 1
            if tiledLayer.isOnTileLayer(column, nextRow):
                geographicMapCellPositionNeighbor = geographicMapCellPositionFactory.getAt(column, nextRow)
                graph.addEdge(geographicMapCellPosition, geographicMapCellPositionNeighbor)
    

    # throws Exception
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
        for index in range(len(CellPositionArray) - 1, 0 - 1, -1):
            overPassGeographicMapCellPosition = CellPositionArray[index]
            self.logUtil.putF("Fixing Over Pass: " + unicode(overPassGeographicMapCellPosition.getColumn()) + ", " + unicode(overPassGeographicMapCellPosition.getRow()), self, "fixOverPassEdges")
            underPassGeographicMapCellPosition = geographicMapCellPositionFactory.getAt(overPassGeographicMapCellPosition.getColumn(), overPassGeographicMapCellPosition.getRow())
            rightUnderPassGeographicMapCellPosition = geographicMapCellPositionFactory.getAt(overPassGeographicMapCellPosition.getColumn() + 1, overPassGeographicMapCellPosition.getRow())
            leftUnderPassGeographicMapCellPosition = geographicMapCellPositionFactory.getAt(overPassGeographicMapCellPosition.getColumn() - 1, overPassGeographicMapCellPosition.getRow())
            graph.removeEdge(underPassGeographicMapCellPosition, rightUnderPassGeographicMapCellPosition)
            graph.removeEdge(underPassGeographicMapCellPosition, leftUnderPassGeographicMapCellPosition)
            graph.addVertex(overPassGeographicMapCellPosition)
            graph.addEdge(overPassGeographicMapCellPosition, rightUnderPassGeographicMapCellPosition)
            graph.addEdge(overPassGeographicMapCellPosition, leftUnderPassGeographicMapCellPosition)
    

    # throws Exception
    def fixPath(self, startPathFindingNodeList, endPathFindingNodeList, pathList):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMapUtil import BasicGeographicMapUtil
        from ab.org.allbinary.media.graphics.geography.pathfinding.PathFindingNode import PathFindingNode
        for index in range(startPathFindingNodeList.size() - 1, 0 - 1, -1):
            endPathFindingNode = endPathFindingNodeList.get(index)
            startPathFindingNode = startPathFindingNodeList.get(index)
            if BasicGeographicMapUtil.getInstance().isSameCellPosition(startPathFindingNode.geographicMapCellPosition, endPathFindingNode.geographicMapCellPosition):
                if pathList.remove(endPathFindingNode.geographicMapCellPosition):
                    pathList.remove(startPathFindingNode.geographicMapCellPosition)
                    pathList.addAt(0, startPathFindingNode.geographicMapCellPosition)
        self.removeOverPassEdges(pathList)
    

    # throws Exception
    def removeOverPassEdges(self, pathList):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.graphics.CellPosition import CellPosition
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMapCellPositionFactory import BasicGeographicMapCellPositionFactory
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        from ab.org.allbinary.media.graphics.geography.map.racetrack.RaceTrackGeographicMap import RaceTrackGeographicMap
        geographicMapCellPositionFactory = self.geographicMapInterface.getGeographicMapCellPositionFactory()
        raceTrackGeographicMap = self.geographicMapInterface
        CellPositionArray = raceTrackGeographicMap.getRaceTrackData().getOverPassGeographicMapCellPositionArray()
        for index in range(len(CellPositionArray) - 1, 0 - 1, -1):
            overPassGeographicMapCellPosition = CellPositionArray[index]
            underPassGeographicMapCellPosition = geographicMapCellPositionFactory.getAt(overPassGeographicMapCellPosition.getColumn(), overPassGeographicMapCellPosition.getRow())
            indexOf = pathList.indexOf(overPassGeographicMapCellPosition)
            if indexOf != -1:
                pathList.set(indexOf, underPassGeographicMapCellPosition)
    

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


