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


#1.4.2
class PathFinderGraphVisitorBase(object):
    

    # throws Exception
    @java_hints(graph="object", startPathFindingNodeList="BasicArrayList", endPathFindingNodeList="BasicArrayList")
    def visit(self, graph, startPathFindingNodeList, endPathFindingNodeList):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        raise RuntimeError()
    

    # throws Exception
    @java_hints(startPathFindingNodeList="BasicArrayList", endPathFindingNodeList="BasicArrayList", pathList="BasicArrayList")
    def fixPath(self, startPathFindingNodeList, endPathFindingNodeList, pathList):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        raise RuntimeError()
    

    @java_hints(graphPath="object")
    def isValid(self, graphPath):
        raise RuntimeError()
    

    @java_hints(graphPath="object")
    def getInvalidReason(self, graphPath):
        raise RuntimeError()
# from org.allbinary.util.BasicArrayList import BasicArrayList


