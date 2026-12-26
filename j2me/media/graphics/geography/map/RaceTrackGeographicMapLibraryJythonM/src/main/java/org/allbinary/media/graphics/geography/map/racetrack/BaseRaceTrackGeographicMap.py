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
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
from ab.org.allbinary.media.graphics.geography.map.racetrack.RaceTrackGeographicMapInterface import RaceTrackGeographicMapInterface


@java_inherited_overloads
class BaseRaceTrackGeographicMap(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(BasicGeographicMap, RaceTrackGeographicMapInterface))
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("raceTrackInfo", None)
        vars(self).setdefault("raceTrackData", None)
        vars(self).setdefault("miniGeographicMap", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        if "raceTrackInfo" not in vars(self): self.raceTrackInfo = None
        if "raceTrackData" not in vars(self): self.raceTrackData = None
        if "miniGeographicMap" not in vars(self): self.miniGeographicMap = None
    

    @java_hints(raceTrackInfo="RaceTrackInfo", raceTrackData="RaceTrackData", tiledLayer="AllBinaryTiledLayer", miniGeographicMap="BasicGeographicMap", geographicMapCellPositionFactoryInterface="GeographicMapCellPositionFactoryInterface", geographicMapCellPositionBaseFactory="GeographicMapCellPositionBaseFactory", geographicMapCellTypeFactory="GeographicMapCellTypeFactory")
    def __init__(self, raceTrackInfo, raceTrackData, tiledLayer, miniGeographicMap, geographicMapCellPositionFactoryInterface, geographicMapCellPositionBaseFactory, geographicMapCellTypeFactory):
        BaseRaceTrackGeographicMap._java_defaults(self)
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.org.allbinary.game.layer.AllBinaryTiledLayer import AllBinaryTiledLayer
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPositionBaseFactory import GeographicMapCellPositionBaseFactory
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPositionFactoryInterface import GeographicMapCellPositionFactoryInterface
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellTypeFactory import GeographicMapCellTypeFactory
        super(BaseRaceTrackGeographicMap, self).__init__(raceTrackInfo.getId(), raceTrackInfo.getName(), raceTrackData.getCellTypeIdToGeographicMapCellTypeArray(), tiledLayer, raceTrackInfo.getForegroundBasicColor(), raceTrackInfo.getBackgroundBasicColor(), geographicMapCellPositionFactoryInterface, geographicMapCellPositionBaseFactory, geographicMapCellTypeFactory)
        BaseRaceTrackGeographicMap._init_fields(self)
        self.raceTrackInfo = raceTrackInfo
        self.raceTrackData = raceTrackData
        self.miniGeographicMap = miniGeographicMap
        miniTiledLayer = self.miniGeographicMap.getAllBinaryTiledLayer()
        if miniTiledLayer.getColumns() != self.getGeographicMapCellPositionFactory().getColumns():
            error = unicode(StringMaker().append("RaceTrackMap has incorrect Mini Map columns: ").appendint(int(miniTiledLayer.getColumns())).append(" != ").appendint(int(self.getGeographicMapCellPositionFactory().getColumns())))
            commonStrings = CommonStrings.getInstance()
            self.logUtil.putF(commonStrings.EXCEPTION, self, commonStrings.CONSTRUCTOR)
            raise Exception(error)
        if miniTiledLayer.getRows() != self.getGeographicMapCellPositionFactory().getRows():
            error = "RaceTrackMap has incorrect Mini Map rows"
            commonStrings = CommonStrings.getInstance()
            self.logUtil.putF(commonStrings.EXCEPTION, self, commonStrings.CONSTRUCTOR)
            raise Exception(error)
    

    def getRaceTrackInfo(self):
        return self.raceTrackInfo
    

    @java_hints(aRaceTrackInfo="RaceTrackInfo")
    def setRaceTrackInfo(self, aRaceTrackInfo):
        self.raceTrackInfo = aRaceTrackInfo
    

    @java_hints(miniBasicGeographicMap="BasicGeographicMap")
    def setMiniBasicGeographicMap(self, miniBasicGeographicMap):
        self.miniGeographicMap = miniBasicGeographicMap
    

    def getMiniBasicGeographicMap(self):
        return self.miniGeographicMap
    

    def getRaceTrackData(self):
        return self.raceTrackData
    

    @java_hints(raceTrackData="RaceTrackData")
    def setRaceTrackData(self, raceTrackData):
        self.raceTrackData = raceTrackData
    

    def getId(self):
        return java_super_call(super(BaseRaceTrackGeographicMap, self), "getId")
    

    def getName(self):
        return java_super_call(super(BaseRaceTrackGeographicMap, self), "getName")
    

    def reset(self):
        java_super_call(super(BaseRaceTrackGeographicMap, self), "reset")
    

    def getAllBinaryTiledLayer(self):
        from ab.org.allbinary.game.layer.AllBinaryTiledLayer import AllBinaryTiledLayer
        return java_super_call(super(BaseRaceTrackGeographicMap, self), "getAllBinaryTiledLayer")
    

    @java_hints(cellTypeId="int")
    def getCellTypeFromMapCellTypeInt(self, cellTypeId):
        return java_super_call(super(BaseRaceTrackGeographicMap, self), "getCellTypeFromMapCellTypeInt", cellTypeId)
    

    # throws Exception
    @java_hints(cellPosition="GeographicMapCellPosition")
    def getCellTypeAt(self, cellPosition):
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellType import GeographicMapCellType
        return java_super_call(super(BaseRaceTrackGeographicMap, self), "getCellTypeAt", cellPosition)
    

    def getForegroundBasicColor(self):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        return java_super_call(super(BaseRaceTrackGeographicMap, self), "getForegroundBasicColor")
    

    def getBackgroundBasicColor(self):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        return java_super_call(super(BaseRaceTrackGeographicMap, self), "getBackgroundBasicColor")
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.game.layer.AllBinaryTiledLayer import AllBinaryTiledLayer
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.media.graphics.geography.map.GeographicMapCellPositionBaseFactory import GeographicMapCellPositionBaseFactory
# from org.allbinary.media.graphics.geography.map.GeographicMapCellPositionFactoryInterface import GeographicMapCellPositionFactoryInterface
# from org.allbinary.media.graphics.geography.map.GeographicMapCellTypeFactory import GeographicMapCellTypeFactory
# from org.allbinary.graphics.color.BasicColor import BasicColor
# from org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
# from org.allbinary.media.graphics.geography.map.GeographicMapCellType import GeographicMapCellType


