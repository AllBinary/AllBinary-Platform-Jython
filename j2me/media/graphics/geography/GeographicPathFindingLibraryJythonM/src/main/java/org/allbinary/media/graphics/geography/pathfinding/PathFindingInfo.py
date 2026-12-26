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
from ab.org.allbinary.media.graphics.geography.pathfinding.PathFindingInfoInterface import PathFindingInfoInterface


class PathFindingInfo(PathFindingInfoInterface):
    NULL_PATH_FINDING_INFO = None

    def _init_fields(self):
        self.pathFinder = GeographicPathFinderBase.NULL_GEOGRAPHIC_PATH_FINDER_BASE
        if "startPathFindingNodeList" not in vars(self): self.startPathFindingNodeList = None
        if "endPathFindingNodeList" not in vars(self): self.endPathFindingNodeList = None
        if "pathFindingNodeCostInfoFactoryInterface" not in vars(self): self.pathFindingNodeCostInfoFactoryInterface = None
    

    @java_hints(pathFindingNodeCostInfoFactoryInterface="PathFindingNodeCostInfoFactoryBase", startPathFindingNodeList="BasicArrayList", endPathFindingNodeList="BasicArrayList")
    def __init__(self, pathFindingNodeCostInfoFactoryInterface, startPathFindingNodeList, endPathFindingNodeList):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        PathFindingInfo._init_fields(self)
        self.pathFindingNodeCostInfoFactoryInterface = pathFindingNodeCostInfoFactoryInterface
        self.startPathFindingNodeList = startPathFindingNodeList
        self.endPathFindingNodeList = endPathFindingNodeList
    

    def getStartPathFindingNodeList(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        return self.startPathFindingNodeList
    

    def getEndPathFindingNodeList(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        return self.endPathFindingNodeList
    

    def getPathFinder(self):
        return self.pathFinder
    

    @java_hints(startPathFindingNode="PathFindingNode")
    def addStartPathFindingNode(self, startPathFindingNode):
        self.startPathFindingNodeList.add(startPathFindingNode)
    

    @java_hints(endPathFindingNode="PathFindingNode")
    def addEndPathFindingNode(self, endPathFindingNode):
        self.endPathFindingNodeList.add(endPathFindingNode)
    

    @java_hints(pathFinder="GeographicPathFinderBase")
    def setPathFinder(self, pathFinder):
        self.pathFinder = pathFinder
    

    def getPathFindingNodeCostInfoFactoryInterface(self):
        return self.pathFindingNodeCostInfoFactoryInterface
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListUtil import BasicArrayListUtil
from ab.org.allbinary.media.graphics.geography.pathfinding.GeographicPathFinderBase import GeographicPathFinderBase


def _PathFindingInfo_NULL_PATH_FINDING_INFO():
    from ab.org.allbinary.media.graphics.geography.pathfinding.PathFindingNodeCostInfoFactoryBase import PathFindingNodeCostInfoFactoryBase
    from ab.org.allbinary.util.BasicArrayListUtil import BasicArrayListUtil
    return PathFindingInfo(PathFindingNodeCostInfoFactoryBase.NULL_PATH_FINDING_NODE_COST_INFO_FACTORY_BASE, BasicArrayListUtil.getInstance().getImmutableInstance(), BasicArrayListUtil.getInstance().getImmutableInstance())

lazy_static(PathFindingInfo, "NULL_PATH_FINDING_INFO", _PathFindingInfo_NULL_PATH_FINDING_INFO)

