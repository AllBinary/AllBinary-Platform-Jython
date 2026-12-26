# -*- coding: utf-8 -*-
#
# AllBinary Open License Version 1
# Copyright (c) 2006 AllBinary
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

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.media.graphics.geography.pathfinding.PathFindingNode import PathFindingNode


@java_inherited_overloads
class PathFindingNodeCost(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(PathFindingNode, object))
    NULL_PATH_FINDING_NODE_COST_ARRAY_ARRAY = [[None] * (0) for _ in range(0)]
    def _java_defaults(self):
        vars(self).setdefault("commonSeps", None)
        vars(self).setdefault("pathFindingNodeCostInfoP", None)

    def _init_fields(self):
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        self.commonSeps = CommonSeps.getInstance()
        if "pathFindingNodeCostInfoP" not in vars(self): self.pathFindingNodeCostInfoP = None
    

    @java_hints(parent="object", geographicMapCellPosition="GeographicMapCellPosition", pathFindingNodeCostInfo="PathFindingNodeCostInfo")
    def __init__(self, parent, geographicMapCellPosition, pathFindingNodeCostInfo):
        PathFindingNodeCost._java_defaults(self)
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        super(PathFindingNodeCost, self).__init__(parent, geographicMapCellPosition)
        PathFindingNodeCost._init_fields(self)
        self.pathFindingNodeCostInfoP = pathFindingNodeCostInfo
        if self.geographicMapCellPosition is None:
            raise Exception("No GeographicMapCellPosition")
        if self.getPathFindingNodeCostInfo() is None:
            raise Exception("No PathFindingNodeCostInfo")
    

    def getPathFindingNodeCostInfo(self):
        return self.pathFindingNodeCostInfoP
    

    @java_hints(pathFindingNodeCostInfo="PathFindingNodeCostInfo")
    def setPathFindingNodeCostInfo(self, pathFindingNodeCostInfo):
        self.pathFindingNodeCostInfoP = pathFindingNodeCostInfo
    

    @java_hints(pathFindingNodeCost="PathFindingNodeCost")
    def compareTo(self, pathFindingNodeCost):
        return self.pathFindingNodeCostInfoP.compareTo(pathFindingNodeCost.pathFindingNodeCostInfoP)
    

    def toString(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonLabels import CommonLabels
        stringBuffer = StringMaker()
        stringBuffer.append(__import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_name"]).java_class_name(type(self)))
        stringBuffer.append(CommonLabels.getInstance().COLON_SEP)
        stringBuffer.append(unicode(self.getPathFindingNodeCostInfo()))
        stringBuffer.append(" Path: ")
        stringBuffer.append(unicode(self.geographicMapCellPosition))
        pathFindingNode = self.parent
        while pathFindingNode is not None:
            stringBuffer.append(unicode(pathFindingNode.geographicMapCellPosition))
            stringBuffer.append(self.commonSeps.SPACE)
            pathFindingNode = pathFindingNode.parent
        return unicode(stringBuffer)

    def __str__(self):
        return self.toString()
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.string.CommonSeps import CommonSeps
# from org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
# from org.allbinary.string.CommonLabels import CommonLabels


