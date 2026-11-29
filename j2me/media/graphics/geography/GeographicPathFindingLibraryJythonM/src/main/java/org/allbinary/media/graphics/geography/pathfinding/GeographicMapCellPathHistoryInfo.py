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



class GeographicMapCellPathHistoryInfo(object):

    def _init_fields(self):
        from ab.org.allbinary.media.graphics.geography.map.SimpleGeographicMapCellPositionFactory import SimpleGeographicMapCellPositionFactory
        self.previousGeographicMapCellPosition = SimpleGeographicMapCellPositionFactory.NULL_GEOGRAPHIC_MAP_CELL_POSITION
        self.previousOnPathGeographicMapCellPosition = SimpleGeographicMapCellPositionFactory.NULL_GEOGRAPHIC_MAP_CELL_POSITION
        self.nextUnvisitedOnPathGeographicMapCellPosition = SimpleGeographicMapCellPositionFactory.NULL_GEOGRAPHIC_MAP_CELL_POSITION
        self.nextOnPathGeographicMapCellPosition = SimpleGeographicMapCellPositionFactory.NULL_GEOGRAPHIC_MAP_CELL_POSITION
        self.nextChosenOnPathGeographicMapCellPosition = SimpleGeographicMapCellPositionFactory.NULL_GEOGRAPHIC_MAP_CELL_POSITION

    def __init__(self):
        GeographicMapCellPathHistoryInfo._init_fields(self)
    

    def getPreviousGeographicMapCellPosition(self):
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        return self.previousGeographicMapCellPosition
    

    def setPreviousGeographicMapCellPosition(self, previousGeographicMapCellPosition):
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        self.previousGeographicMapCellPosition = previousGeographicMapCellPosition
    

    def getPreviousOnPathGeographicMapCellPosition(self):
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        return self.previousOnPathGeographicMapCellPosition
    

    def setPreviousOnPathGeographicMapCellPosition(self, previousOnPathGeographicMapCellPosition):
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        self.previousOnPathGeographicMapCellPosition = previousOnPathGeographicMapCellPosition
    

    def getNextUnvisitedOnPathGeographicMapCellPosition(self):
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        return self.nextUnvisitedOnPathGeographicMapCellPosition
    

    def setNextUnvisitedOnPathGeographicMapCellPosition(self, nextUnvisitedOnPathGeographicMapCellPosition):
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        self.nextUnvisitedOnPathGeographicMapCellPosition = nextUnvisitedOnPathGeographicMapCellPosition
    

    def getNextOnPathGeographicMapCellPosition(self):
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        return self.nextOnPathGeographicMapCellPosition
    

    def setNextOnPathGeographicMapCellPosition(self, nextOnPathGeographicMapCellPosition):
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        self.nextOnPathGeographicMapCellPosition = nextOnPathGeographicMapCellPosition
    

    def getNextChosenOnPathGeographicMapCellPosition(self):
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        return self.nextChosenOnPathGeographicMapCellPosition
    

    def setNextChosenOnPathGeographicMapCellPosition(self, nextChosenOnPathGeographicMapCellPosition):
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        self.nextChosenOnPathGeographicMapCellPosition = nextChosenOnPathGeographicMapCellPosition
# from org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
# from org.allbinary.media.graphics.geography.map.SimpleGeographicMapCellPositionFactory import SimpleGeographicMapCellPositionFactory


