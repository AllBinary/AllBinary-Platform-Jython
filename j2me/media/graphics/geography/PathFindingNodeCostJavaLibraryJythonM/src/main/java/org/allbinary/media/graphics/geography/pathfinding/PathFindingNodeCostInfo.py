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

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string


class PathFindingNodeCostInfo(object):

    def _init_fields(self):
        self.pathFindingNodeCostInfoData = PathFindingNodeCostInfoData.getInstance()
        if "costFromStartP" not in vars(self): self.costFromStartP = 0
        if "costToEndP" not in vars(self): self.costToEndP = 0
        if "totalCostP" not in vars(self): self.totalCostP = 0
    

    @java_hints(costFromStart="long", costToGoal="long")
    def __init__(self, costFromStart, costToGoal):
        PathFindingNodeCostInfo._init_fields(self)
        self.costFromStartP = costFromStart
        self.costToEndP = costToGoal
        self.setCalculatedTotalCost()
    

    @java_hints(costToEnd="long")
    def setCostToEnd(self, costToEnd):
        self.costToEndP = costToEnd
    

    @java_hints(totalCost="long")
    def setTotalCost(self, totalCost):
        self.totalCostP = totalCost
    

    # throws Exception
    def setCalculatedTotalCost(self):
        self.totalCostP = (_jw if [_jw for _jw in (self.costFromStartP + self.costToEndP,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x8000000000000000) & 0xFFFFFFFFFFFFFFFF) - 0x8000000000000000)
        if self.totalCostP > self.pathFindingNodeCostInfoData.MAX_NODE_COST:
            raise Exception("Max Cost Exceeded")
    

    @java_hints(cost="long")
    def setCostFromStart(self, cost):
        self.costFromStartP = cost
    

    @java_hints(cost="long")
    def addCostFromStart(self, cost):
        self.costFromStartP = (_jw if [_jw for _jw in (self.costFromStartP + cost,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x8000000000000000) & 0xFFFFFFFFFFFFFFFF) - 0x8000000000000000)
    

    @java_hints(pathFindingNodeCostInfo="PathFindingNodeCostInfo")
    def compareTo(self, pathFindingNodeCostInfo):
        if self.totalCostP < pathFindingNodeCostInfo.totalCostP:
            return -1
        elif self.totalCostP > pathFindingNodeCostInfo.totalCostP:
            return 1
        return 0
    

    def toString(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonLabels import CommonLabels
        stringBuffer = StringMaker()
        stringBuffer.append(__import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_name"]).java_class_name(type(self)))
        stringBuffer.append(CommonLabels.getInstance().COLON_SEP)
        stringBuffer.append("CostFromStart: ")
        stringBuffer.appendlong(self.costFromStartP)
        stringBuffer.append(" CostToEnd: ")
        stringBuffer.appendlong(self.costToEndP)
        stringBuffer.append(" TotalCost: ")
        stringBuffer.appendlong(self.totalCostP)
        return unicode(stringBuffer)

    def __str__(self):
        return self.toString()
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.string.CommonLabels import CommonLabels
from ab.org.allbinary.media.graphics.geography.pathfinding.PathFindingNodeCostInfoData import PathFindingNodeCostInfoData


