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


#1.4.2
@java_inherited_overloads
class PathFinderGraphHackVisitor(BasePathFinderGraphVisitor):
    

    def __init__(self, geographicMapInterface, edgeMinimum, minPathWeight, maxPathWeight):
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
        super(PathFinderGraphHackVisitor, self).__init__(geographicMapInterface, edgeMinimum, minPathWeight, maxPathWeight)
    

    # throws Exception
    def visit(self, graph, startPathFindingNodeList, endPathFindingNodeList):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        self.fixStart(graph, startPathFindingNodeList)
        self.fixEnd(graph, endPathFindingNodeList)
        self.fixOverPassEdges(graph)
    

    # throws Exception
    def fixStart(self, graph, startPathFindingNodeList):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        pass
    

    # throws Exception
    def fixEnd(self, graph, endPathFindingNodeList):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        pass
    

    # throws Exception
    def fixOverPassEdges(self, graph):
        pass
    

    # throws Exception
    def fixPath(self, startPathFindingNodeList, endPathFindingNodeList, pathList):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        pass
    

    # throws Exception
    def removeOverPassEdges(self, pathList):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        pass
    

    def isValid(self, graphPath):
        return False
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap


