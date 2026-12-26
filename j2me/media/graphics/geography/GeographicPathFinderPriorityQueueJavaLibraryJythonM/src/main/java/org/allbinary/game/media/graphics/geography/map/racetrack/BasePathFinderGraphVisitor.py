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
from ab.org.allbinary.media.graphics.geography.pathfinding.PathFinderGraphVisitorBase import PathFinderGraphVisitorBase


#1.4.2
@java_inherited_overloads
class BasePathFinderGraphVisitor(PathFinderGraphVisitorBase):
    def _java_defaults(self):
        vars(self).setdefault("geographicMapInterface", None)
        vars(self).setdefault("edgeMinimum", 0)
        vars(self).setdefault("minPathWeight", 0)
        vars(self).setdefault("maxPathWeight", 0)

    def _init_fields(self):
        if "geographicMapInterface" not in vars(self): self.geographicMapInterface = None
        if "edgeMinimum" not in vars(self): self.edgeMinimum = 0
        if "minPathWeight" not in vars(self): self.minPathWeight = 0
        if "maxPathWeight" not in vars(self): self.maxPathWeight = 0
    

    @java_hints(geographicMapInterface="BasicGeographicMap", edgeMinimum="int", minPathWeight="int", maxPathWeight="int")
    def __init__(self, geographicMapInterface, edgeMinimum, minPathWeight, maxPathWeight):
        BasePathFinderGraphVisitor._java_defaults(self)
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
        super(BasePathFinderGraphVisitor, self).__init__()
        BasePathFinderGraphVisitor._init_fields(self)
        self.geographicMapInterface = geographicMapInterface
        self.edgeMinimum = edgeMinimum
        self.minPathWeight = minPathWeight
        self.maxPathWeight = maxPathWeight
    

    # throws Exception
    @java_hints(graph="object", startPathFindingNodeList="BasicArrayList", endPathFindingNodeList="BasicArrayList")
    def visit(self, graph, startPathFindingNodeList, endPathFindingNodeList):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        pass
    

    # throws Exception
    @java_hints(startPathFindingNodeList="BasicArrayList", endPathFindingNodeList="BasicArrayList", pathList="BasicArrayList")
    def fixPath(self, startPathFindingNodeList, endPathFindingNodeList, pathList):
        from ab.org.allbinary.media.graphics.geography.pathfinding.PathFindingNode import PathFindingNode
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        startPathFindingNode = None
        for index in range((_jw if [_jw for _jw in (startPathFindingNodeList.size() - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), 0 - 1, -1):
            startPathFindingNode = startPathFindingNodeList.get(index)
            pathList.remove(startPathFindingNode.geographicMapCellPosition)
            pathList.addAt(0, startPathFindingNode.geographicMapCellPosition)
    

    @java_hints(graphPath="object")
    def isValid(self, graphPath):
        return False
    

    @java_hints(graphPath="object")
    def getInvalidReason(self, graphPath):
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        return StringUtil.getInstance().EMPTY_STRING
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
# from org.allbinary.media.graphics.geography.pathfinding.PathFindingNode import PathFindingNode
# from org.allbinary.util.BasicArrayList import BasicArrayList


