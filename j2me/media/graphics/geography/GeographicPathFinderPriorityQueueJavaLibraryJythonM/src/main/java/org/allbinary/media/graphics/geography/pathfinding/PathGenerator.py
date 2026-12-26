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

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.media.graphics.geography.pathfinding.PathGeneratorInterface import PathGeneratorInterface


class PathGenerator(PathGeneratorInterface):
    SINGLETON = None
    

    @staticmethod
    def getInstance():
        return PathGenerator.SINGLETON
    

    def __init__(self):
        pass
    

    # throws Exception
    @java_hints(geographicMapInterface="object", totalPaths="int")
    def init(self, geographicMapInterface, totalPaths):
        pass
    

    # throws Exception
    @java_hints(geographicMapInterface="BasicGeographicMap", pathFindingInfo="PathFindingInfo", totalPaths="int")
    def getInstanceNoCache(self, geographicMapInterface, pathFindingInfo, totalPaths):
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        geographicMapCellPositionBasicArrayList = self.create(geographicMapInterface, pathFindingInfo, totalPaths)
        return geographicMapCellPositionBasicArrayList
    

    # throws Exception
    @java_hints(geographicMapInterface="BasicGeographicMap", geographicMapCellHistory="GeographicMapCellHistory", pathFindingInfo="PathFindingInfo", totalPaths="int")
    def createList(self, geographicMapInterface, geographicMapCellHistory, pathFindingInfo, totalPaths):
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellHistory import GeographicMapCellHistory
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        raise RuntimeError()
    

    # throws Exception
    @java_hints(geographicMapInterface="BasicGeographicMap", pathFindingInfo="PathFindingInfo", totalPaths="int")
    def create(self, geographicMapInterface, pathFindingInfo, totalPaths):
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        startPathFindingNodeList = pathFindingInfo.getStartPathFindingNodeList()
        endPathFindingNodeList = pathFindingInfo.getEndPathFindingNodeList()
        geographicPathFinderInterface = pathFindingInfo.getPathFinder()
        geographicMapCellPositionBasicArrayList = geographicPathFinderInterface.searchTotalPath(startPathFindingNodeList, endPathFindingNodeList, totalPaths)
        return geographicMapCellPositionBasicArrayList
    

    # throws Exception
    @java_hints(geographicMapInterface="BasicGeographicMap", pathFindingInfo="PathFindingInfo", totalPaths="int", multipassState="MultipassState")
    def createN(self, geographicMapInterface, pathFindingInfo, totalPaths, multipassState):
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        startPathFindingNodeList = pathFindingInfo.getStartPathFindingNodeList()
        endPathFindingNodeList = pathFindingInfo.getEndPathFindingNodeList()
        geographicPathFinderInterface = pathFindingInfo.getPathFinder()
        geographicMapCellPositionBasicArrayList = geographicPathFinderInterface.searchTotalPathN(startPathFindingNodeList, endPathFindingNodeList, totalPaths, multipassState)
        return geographicMapCellPositionBasicArrayList
    

    # throws Exception
    @java_hints(pathList="BasicArrayList", geographicMapCellHistory="GeographicMapCellHistory")
    def isValid(self, pathList, geographicMapCellHistory):
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellHistory import GeographicMapCellHistory
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        raise RuntimeError()
# from org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
# from org.allbinary.media.graphics.geography.map.GeographicMapCellHistory import GeographicMapCellHistory
# from org.allbinary.util.BasicArrayList import BasicArrayList


def _PathGenerator_SINGLETON():
    return PathGenerator()

lazy_static(PathGenerator, "SINGLETON", _PathGenerator_SINGLETON)

