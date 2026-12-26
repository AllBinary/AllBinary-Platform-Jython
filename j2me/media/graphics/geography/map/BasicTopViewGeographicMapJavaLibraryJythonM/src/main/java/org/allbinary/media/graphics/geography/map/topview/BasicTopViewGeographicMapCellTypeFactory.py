# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2022 AllBinary 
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
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_equals
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellTypeFactory import GeographicMapCellTypeFactory


@java_inherited_overloads
class BasicTopViewGeographicMapCellTypeFactory(GeographicMapCellTypeFactory):
    def _java_defaults(self):
        vars(self).setdefault("BLOCK_CELL_TYPE", None)
        vars(self).setdefault("OFF_MAP_CELL_TYPE", None)
        vars(self).setdefault("FLOOR_CELL_TYPE", None)
        vars(self).setdefault("DOOR_CELL_TYPE", None)
        vars(self).setdefault("STAIRS_UP_CELL_TYPE", None)
        vars(self).setdefault("STAIRS_DOWN_CELL_TYPE", None)
        vars(self).setdefault("OTHER_CELL_TYPE", None)
        vars(self).setdefault("maxTileId", 0)

    def _init_fields(self):
        if "BLOCK_CELL_TYPE" not in vars(self): self.BLOCK_CELL_TYPE = None
        if "OFF_MAP_CELL_TYPE" not in vars(self): self.OFF_MAP_CELL_TYPE = None
        if "FLOOR_CELL_TYPE" not in vars(self): self.FLOOR_CELL_TYPE = None
        if "DOOR_CELL_TYPE" not in vars(self): self.DOOR_CELL_TYPE = None
        if "STAIRS_UP_CELL_TYPE" not in vars(self): self.STAIRS_UP_CELL_TYPE = None
        if "STAIRS_DOWN_CELL_TYPE" not in vars(self): self.STAIRS_DOWN_CELL_TYPE = None
        if "OTHER_CELL_TYPE" not in vars(self): self.OTHER_CELL_TYPE = None
        if "maxTileId" not in vars(self): self.maxTileId = 0
    

    @java_hints(tileTypeToTileIdsMap="ABHashtable[object, object]", maxTileId="int")
    def __init__(self, tileTypeToTileIdsMap, maxTileId):
        BasicTopViewGeographicMapCellTypeFactory._java_defaults(self)
        from ab.org.allbinary.media.graphics.geography.map.topview.BasicTopViewGeographicMapStrings import BasicTopViewGeographicMapStrings
        from ab.org.allbinary.media.graphics.geography.map.topview.BasicTopViewGeographicMapCellType import BasicTopViewGeographicMapCellType
        from ab.org.allbinary.media.graphics.geography.map.topview.BasicTopViewGeographicMapCellType import BasicTopViewGeographicMapCellType
        from ab.org.allbinary.media.graphics.geography.map.topview.BasicTopViewGeographicMapCellType import BasicTopViewGeographicMapCellType
        from ab.org.allbinary.media.graphics.geography.map.topview.BasicTopViewGeographicMapCellType import BasicTopViewGeographicMapCellType
        from ab.org.allbinary.media.graphics.geography.map.topview.BasicTopViewGeographicMapCellType import BasicTopViewGeographicMapCellType
        from ab.org.allbinary.media.graphics.geography.map.topview.BasicTopViewGeographicMapCellType import BasicTopViewGeographicMapCellType
        from ab.org.allbinary.media.graphics.geography.map.topview.BasicTopViewGeographicMapCellType import BasicTopViewGeographicMapCellType
        from ab.org.allbinary.media.graphics.geography.map.topview.BasicTopViewGeographicMapCellType import BasicTopViewGeographicMapCellType
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellType import GeographicMapCellType
        from ab.org.allbinary.media.graphics.geography.map.racetrack.RaceTrackGeographicMapCellType import RaceTrackGeographicMapCellType
        from ab.org.allbinary.util.ABHashtable import ABHashtable
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.HashtableUtil import HashtableUtil
        super(BasicTopViewGeographicMapCellTypeFactory, self).__init__()
        BasicTopViewGeographicMapCellTypeFactory._init_fields(self)
        commonStrings = CommonStrings.getInstance()
        self.logUtil.putF(commonStrings.START, self, commonStrings.CONSTRUCTOR)
        self.maxTileId = maxTileId
        basicTopViewGeographicMapStrings = BasicTopViewGeographicMapStrings.getInstance()
        geographicMapCellTypeFactory = GeographicMapCellTypeFactory.getInstance()
        geographicMapCellTypeArray = geographicMapCellTypeFactory.getGeographicMapCellTypeArray()
        type_ = 0
        if geographicMapCellTypeArray[type_] is None:
            RaceTrackGeographicMapCellType(CommonStrings.getInstance().UNKNOWN, type_, 999, 0)
        else:
            pass
        BLOCK_CELL_TYPE = BasicTopViewGeographicMapCellType.createType(basicTopViewGeographicMapStrings.DEFAULT, 1, 1)
        OFF_MAP_CELL_TYPE = BLOCK_CELL_TYPE
        FLOOR_CELL_TYPE = BLOCK_CELL_TYPE
        DOOR_CELL_TYPE = BLOCK_CELL_TYPE
        STAIRS_UP_CELL_TYPE = BLOCK_CELL_TYPE
        STAIRS_DOWN_CELL_TYPE = BLOCK_CELL_TYPE
        OTHER_CELL_TYPE = BLOCK_CELL_TYPE
        keyArray = HashtableUtil.getInstance().getKeysAsArray(tileTypeToTileIdsMap)
        size = len(keyArray)
        idsWithTypeList = None
        key = None
        basicPlatormGeographicMapCellType = None
        for index in range(0, size):
            key = keyArray[index]
            idsWithTypeList = tileTypeToTileIdsMap.get(key)
            if java_equals(key, basicTopViewGeographicMapStrings.WALL):
                basicPlatormGeographicMapCellType = BasicTopViewGeographicMapCellType(basicTopViewGeographicMapStrings.WALL, idsWithTypeList, 1000)
                BLOCK_CELL_TYPE = basicPlatormGeographicMapCellType
            elif java_equals(key, basicTopViewGeographicMapStrings.OFF_MAP):
                basicPlatormGeographicMapCellType = BasicTopViewGeographicMapCellType(basicTopViewGeographicMapStrings.OFF_MAP, idsWithTypeList, 1001)
                OFF_MAP_CELL_TYPE = basicPlatormGeographicMapCellType
            elif java_equals(key, basicTopViewGeographicMapStrings.FLOOR):
                basicPlatormGeographicMapCellType = BasicTopViewGeographicMapCellType(basicTopViewGeographicMapStrings.FLOOR, idsWithTypeList, 1)
                FLOOR_CELL_TYPE = basicPlatormGeographicMapCellType
            elif java_equals(key, basicTopViewGeographicMapStrings.DOOR):
                basicPlatormGeographicMapCellType = BasicTopViewGeographicMapCellType(basicTopViewGeographicMapStrings.DOOR, idsWithTypeList, 1)
                DOOR_CELL_TYPE = basicPlatormGeographicMapCellType
            elif java_equals(key, basicTopViewGeographicMapStrings.STAIRS_UP):
                basicPlatormGeographicMapCellType = BasicTopViewGeographicMapCellType(basicTopViewGeographicMapStrings.STAIRS_UP, idsWithTypeList, 1)
                STAIRS_UP_CELL_TYPE = basicPlatormGeographicMapCellType
            elif java_equals(key, basicTopViewGeographicMapStrings.STAIRS_DOWN):
                basicPlatormGeographicMapCellType = BasicTopViewGeographicMapCellType(basicTopViewGeographicMapStrings.STAIRS_DOWN, idsWithTypeList, 1)
                STAIRS_DOWN_CELL_TYPE = basicPlatormGeographicMapCellType
            elif java_equals(key, basicTopViewGeographicMapStrings.OTHER):
                basicPlatormGeographicMapCellType = BasicTopViewGeographicMapCellType(basicTopViewGeographicMapStrings.OTHER, idsWithTypeList, 1)
                OTHER_CELL_TYPE = basicPlatormGeographicMapCellType
        self.BLOCK_CELL_TYPE = BLOCK_CELL_TYPE
        self.OFF_MAP_CELL_TYPE = OFF_MAP_CELL_TYPE
        self.FLOOR_CELL_TYPE = FLOOR_CELL_TYPE
        self.DOOR_CELL_TYPE = DOOR_CELL_TYPE
        self.STAIRS_UP_CELL_TYPE = STAIRS_UP_CELL_TYPE
        self.STAIRS_DOWN_CELL_TYPE = STAIRS_DOWN_CELL_TYPE
        self.OTHER_CELL_TYPE = OTHER_CELL_TYPE
        type_ = (_jw if [_jw for _jw in (self.maxTileId - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
        if geographicMapCellTypeArray[type_] is None:
            RaceTrackGeographicMapCellType(commonStrings.START, type_, 1, 0)
        else:
            pass
        type_ = (_jw if [_jw for _jw in (self.maxTileId - 2,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
        if geographicMapCellTypeArray[type_] is None:
            RaceTrackGeographicMapCellType(commonStrings.START, type_, 1, 0)
        else:
            pass
    

    def getStartType(self):
        return (_jw if [_jw for _jw in (self.maxTileId - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
    

    def getEndType(self):
        return (_jw if [_jw for _jw in (self.maxTileId - 2,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
    

    def getEmptyType(self):
        return self.FLOOR_CELL_TYPE.getTypes()[0]
    

    @java_hints(cellType="GeographicMapCellType")
    def isPath(self, cellType):
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellType import GeographicMapCellType
        if self.FLOOR_CELL_TYPE.isType(cellType):
            return True
        return False
    

    def toString(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        return unicode(StringMaker().append("key: WALL/BLOCK_CELL_TYPE: ").append(unicode(self.BLOCK_CELL_TYPE)).append("key: FLOOR_CELL_TYPE: ").append(unicode(self.FLOOR_CELL_TYPE)).append("key: OTHER_CELL_TYPE: ").append(unicode(self.OTHER_CELL_TYPE)).append("key: OFF_MAP_CELL_TYPE: ").append(unicode(self.OFF_MAP_CELL_TYPE)).append("key: DOOR_CELL_TYPE: ").append(unicode(self.DOOR_CELL_TYPE)).append("key: STAIRS_DOWN_CELL_TYPE: ").append(unicode(self.STAIRS_DOWN_CELL_TYPE)).append("key: STAIRS_UP_CELL_TYPE: ").append(unicode(self.STAIRS_UP_CELL_TYPE)))

    def __str__(self):
        return self.toString()
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.media.graphics.geography.map.GeographicMapCellType import GeographicMapCellType
# from org.allbinary.media.graphics.geography.map.racetrack.RaceTrackGeographicMapCellType import RaceTrackGeographicMapCellType
# from org.allbinary.util.ABHashtable import ABHashtable
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.HashtableUtil import HashtableUtil


