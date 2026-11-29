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



class PathFindingNode(object):

    def _init_fields(self):
        from ab.org.allbinary.logic.NullUtil import NullUtil
        from ab.org.allbinary.media.graphics.geography.map.SimpleGeographicMapCellPositionFactory import SimpleGeographicMapCellPositionFactory
        self.parent = NullUtil.getInstance().NULL_OBJECT
        self.geographicMapCellPosition = SimpleGeographicMapCellPositionFactory.NULL_GEOGRAPHIC_MAP_CELL_POSITION
    

    def __init__(self, parent, geographicMapCellPosition):
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        from ab.org.allbinary.media.graphics.geography.map.SimpleGeographicMapCellPositionFactory import SimpleGeographicMapCellPositionFactory
        PathFindingNode._init_fields(self)
        self.parent = parent
        self.setGeographicMapCellPositionP(geographicMapCellPosition)
        if self.geographicMapCellPosition == SimpleGeographicMapCellPositionFactory.NULL_GEOGRAPHIC_MAP_CELL_POSITION:
            raise Exception("No GeographicMapCellPosition")
    

    def getParentP(self):
        return self.parent
    

    def setGeographicMapCellPositionP(self, geographicMapCellPosition):
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        self.geographicMapCellPosition = geographicMapCellPosition
    

    def toString(self):
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonLabels import CommonLabels
        stringBuffer = StringMaker()
        stringBuffer.append(__import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_name"]).java_class_name(type(self)))
        stringBuffer.append(CommonLabels.getInstance().COLON_SEP)
        stringBuffer.append(" Path: ")
        stringBuffer.append(unicode(self.geographicMapCellPosition))
        pathFindingNode = self.getParentP()
        while pathFindingNode is not None:
            stringBuffer.append(unicode(pathFindingNode.geographicMapCellPosition))
            stringBuffer.append(CommonSeps.getInstance().SPACE)
            pathFindingNode = pathFindingNode.getParentP()
        return unicode(stringBuffer)

    def __str__(self):
        return self.toString()
# from org.allbinary.logic.NullUtil import NullUtil
# from org.allbinary.string.CommonSeps import CommonSeps
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
# from org.allbinary.media.graphics.geography.map.SimpleGeographicMapCellPositionFactory import SimpleGeographicMapCellPositionFactory
# from org.allbinary.string.CommonLabels import CommonLabels


