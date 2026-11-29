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
# package org.allbinary.media.graphics.geography.map.racetrack

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.org.allbinary.media.graphics.geography.map.racetrack.BaseRaceTrackGeographicMap import BaseRaceTrackGeographicMap


@java_inherited_overloads
class RaceTrackGeographicMap(BaseRaceTrackGeographicMap):
    def _java_defaults(self):
        vars(self).setdefault("customMapGenerator", None)

    def _init_fields(self):
        if "customMapGenerator" not in vars(self): self.customMapGenerator = None
    

    def __init__(self, raceTrackInfo, raceTrackData, tiledLayerFactoryInterface, geographicMapCellPositionFactoryInterface, geographicMapCellPositionBaseFactory, geographicMapCellTypeFactory, customMapGeneratorBaseFactory):
        RaceTrackGeographicMap._java_defaults(self)
        from ab.org.allbinary.media.graphics.geography.map.racetrack.BasicGeographicMapFactory import BasicGeographicMapFactory
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPositionBaseFactory import GeographicMapCellPositionBaseFactory
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPositionFactoryInterface import GeographicMapCellPositionFactoryInterface
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellTypeFactory import GeographicMapCellTypeFactory
        super(RaceTrackGeographicMap, self).__init__(raceTrackInfo, raceTrackData, tiledLayerFactoryInterface.getInstance(raceTrackInfo, raceTrackData), BasicGeographicMapFactory().getInstance(raceTrackInfo, raceTrackData, tiledLayerFactoryInterface, geographicMapCellPositionFactoryInterface, geographicMapCellTypeFactory), geographicMapCellPositionFactoryInterface, geographicMapCellPositionBaseFactory, geographicMapCellTypeFactory)
        RaceTrackGeographicMap._init_fields(self)
        self.customMapGenerator = customMapGeneratorBaseFactory.create(self)
    

    def getCustomMapGenerator(self):
        return self.customMapGenerator
    

    # throws Exception
    def isValid(self, geographicMapCellPosition):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        customMapArray = self.customMapGenerator.getCustomMapArray()
        if geographicMapCellPosition.getColumn() >= len(customMapArray[0]):
            stringBuffer = StringMaker()
            stringBuffer.append("Column: ")
            stringBuffer.appendint(int(geographicMapCellPosition.getColumn()))
            stringBuffer.append(" not in: ")
            stringBuffer.appendint(len(customMapArray[0]))
            self.logUtil.putF(unicode(stringBuffer), self, self.commonStrings.IS_VALID)
            if geographicMapCellPosition.getColumn() == len(customMapArray[0]):
                return True
            else:
                return False
        elif geographicMapCellPosition.getRow() > len(customMapArray):
            stringBuffer = StringMaker()
            stringBuffer.append("Row: ")
            stringBuffer.appendint(int(geographicMapCellPosition.getRow()))
            stringBuffer.append(" not in: ")
            stringBuffer.appendint(len(customMapArray))
            self.logUtil.putF(unicode(stringBuffer), self, self.commonStrings.IS_VALID)
            if geographicMapCellPosition.getRow() == len(customMapArray):
                return True
            else:
                return False
        return True
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
# from org.allbinary.media.graphics.geography.map.GeographicMapCellPositionBaseFactory import GeographicMapCellPositionBaseFactory
# from org.allbinary.media.graphics.geography.map.GeographicMapCellPositionFactoryInterface import GeographicMapCellPositionFactoryInterface
# from org.allbinary.media.graphics.geography.map.GeographicMapCellTypeFactory import GeographicMapCellTypeFactory


