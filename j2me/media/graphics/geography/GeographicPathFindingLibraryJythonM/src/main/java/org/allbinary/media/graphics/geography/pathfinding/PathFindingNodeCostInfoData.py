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

from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.java.lang.JavaRuntimeStatic import lazy_static


class PathFindingNodeCostInfoData(object):
    instance = None

    def _init_fields(self):
        self.MAX_TOTAL_COST = 2147483647
        self.MAX_NODE_COST = java_divide(2147483647, 10000)
    

    @staticmethod
    def getInstance():
        return PathFindingNodeCostInfoData.instance
    

    def __init__(self):
        PathFindingNodeCostInfoData._init_fields(self)


def _PathFindingNodeCostInfoData_instance():
    return PathFindingNodeCostInfoData()

lazy_static(PathFindingNodeCostInfoData, "instance", _PathFindingNodeCostInfoData_instance)

