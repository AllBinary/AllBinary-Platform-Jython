# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2025 AllBinary 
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

from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.media.graphics.geography.map.racetrack.RaceTrackGeographicMapInterface import RaceTrackGeographicMapInterface


class NullRaceTrackGeographicMap(RaceTrackGeographicMapInterface):
    NULL_RACE_TRACK_GEOGRAPHIC_MAP = None
    

    def getId(self):
        raise RuntimeError()
    

    def getName(self):
        raise RuntimeError()
    

    def reset(self):
        raise RuntimeError()
    

    def getAllBinaryTiledLayer(self):
        from ab.org.allbinary.game.layer.AllBinaryTiledLayer import AllBinaryTiledLayer
        raise RuntimeError()
    

    # throws Exception
    def getCellPositionsAt(self, layer, currentCellPositionArray, cellPositionArray):
        from ab.org.allbinary.layer.Layer import Layer
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        raise RuntimeError()
    

    # throws Exception
    def getCellPositionAtXY(self, x, y):
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        raise RuntimeError()
    

    # throws Exception
    def getCellPositionAtXYNoThrow(self, x, y):
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        raise RuntimeError()
    

    def getCellTypeFromMapCellTypeInt(self, cellTypeId):
        raise RuntimeError()
    

    # throws Exception
    def getCellTypeAtXY(self, x, y):
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellType import GeographicMapCellType
        raise RuntimeError()
    

    # throws Exception
    def getCellTypeAt(self, geographicMapCellPosition):
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellType import GeographicMapCellType
        raise RuntimeError()
    

    def getGeographicMapCellPositionFactory(self):
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMapCellPositionFactory import BasicGeographicMapCellPositionFactory
        raise RuntimeError()
    

    def getGeographicMapCellPositionFactoryInterface(self):
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPositionFactoryInterface import GeographicMapCellPositionFactoryInterface
        raise RuntimeError()
    

    def getForegroundBasicColor(self):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        raise RuntimeError()
    

    def getBackgroundBasicColor(self):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        raise RuntimeError()
    

    def getRaceTrackInfo(self):
        raise RuntimeError()
    

    def setRaceTrackInfo(self, aRaceTrackInfo):
        raise RuntimeError()
    

    def getRaceTrackData(self):
        raise RuntimeError()
    

    def setRaceTrackData(self, raceTrackData):
        raise RuntimeError()
# from org.allbinary.game.layer.AllBinaryTiledLayer import AllBinaryTiledLayer
# from org.allbinary.graphics.color.BasicColor import BasicColor
# from org.allbinary.layer.Layer import Layer
# from org.allbinary.media.graphics.geography.map.BasicGeographicMapCellPositionFactory import BasicGeographicMapCellPositionFactory
# from org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
# from org.allbinary.media.graphics.geography.map.GeographicMapCellPositionFactoryInterface import GeographicMapCellPositionFactoryInterface
# from org.allbinary.media.graphics.geography.map.GeographicMapCellType import GeographicMapCellType


def _NullRaceTrackGeographicMap_NULL_RACE_TRACK_GEOGRAPHIC_MAP():
    return NullRaceTrackGeographicMap()

lazy_static(NullRaceTrackGeographicMap, "NULL_RACE_TRACK_GEOGRAPHIC_MAP", _NullRaceTrackGeographicMap_NULL_RACE_TRACK_GEOGRAPHIC_MAP)

