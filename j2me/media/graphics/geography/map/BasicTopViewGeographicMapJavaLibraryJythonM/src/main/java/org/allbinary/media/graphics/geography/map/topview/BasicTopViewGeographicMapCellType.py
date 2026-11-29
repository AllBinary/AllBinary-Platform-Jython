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
# package org.allbinary.media.graphics.geography.map.topview

from __future__ import absolute_import, division, print_function, unicode_literals



class BasicTopViewGeographicMapCellType(object):

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        if "name" not in vars(self): self.name = None
        if "cost" not in vars(self): self.cost = 0
        if "types" not in vars(self): self.types = None
    

    @staticmethod
    def createType(name, type_, cost):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListS import BasicArrayListS
        types = BasicArrayListS(1)
        types.add(type_)
        return BasicTopViewGeographicMapCellType(name, types, cost)
    

    def __init__(self, name, types, cost):
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellTypeFactory import GeographicMapCellTypeFactory
        from ab.org.allbinary.media.graphics.geography.map.racetrack.RaceTrackGeographicMapCellType import RaceTrackGeographicMapCellType
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        BasicTopViewGeographicMapCellType._init_fields(self)
        size = types.size()
        typeArray = [0] * (size)
        typeAsInteger = None
        type_ = 0
        for index in range(0, size):
            typeAsInteger = (types.get(index))
            type_ = int(typeAsInteger)
            if GeographicMapCellTypeFactory.getInstance().getGeographicMapCellTypeArray()[type_] is None:
                RaceTrackGeographicMapCellType(name, type_, cost, 0)
            else:
                pass
            typeArray[index] = type_
        self.name = name
        self.cost = cost
        self.types = typeArray
    

    def isType(self, type_):
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellType import GeographicMapCellType
        return self.hasType(type_.getType())
    

    def hasType(self, type_):
        size = len(self.types)
        for index in range(0, size):
            if self.types[index] == type_:
                return True
        return False
    

    def getTypes(self):
        return self.types
    

    def toString(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        stringMaker = StringMaker()
        size = len(self.types)
        for index in range(0, size):
            stringMaker.appendint(self.types[index]).append(CommonSeps.getInstance().COMMA)
        return unicode(stringMaker)

    def __str__(self):
        return self.toString()
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.media.graphics.geography.map.GeographicMapCellType import GeographicMapCellType
# from org.allbinary.media.graphics.geography.map.GeographicMapCellTypeFactory import GeographicMapCellTypeFactory
# from org.allbinary.media.graphics.geography.map.racetrack.RaceTrackGeographicMapCellType import RaceTrackGeographicMapCellType
# from org.allbinary.string.CommonSeps import CommonSeps
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListS import BasicArrayListS


