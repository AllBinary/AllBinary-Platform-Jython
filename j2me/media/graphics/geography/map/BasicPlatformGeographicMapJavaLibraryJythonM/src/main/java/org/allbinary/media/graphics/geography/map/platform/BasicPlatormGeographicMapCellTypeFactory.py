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
# package org.allbinary.media.graphics.geography.map.platform

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_equals
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellTypeFactory import GeographicMapCellTypeFactory


@java_inherited_overloads
class BasicPlatormGeographicMapCellTypeFactory(GeographicMapCellTypeFactory):
    def _java_defaults(self):
        vars(self).setdefault("enumerationUtil", None)
        vars(self).setdefault("BLOCK_CELL_TYPE", None)
        vars(self).setdefault("JUMP_THRU_CELL_TYPE", None)
        vars(self).setdefault("LADDER_CELL_TYPE", None)
        vars(self).setdefault("maxTileId", 0)

    def _init_fields(self):
        from ab.org.allbinary.util.EnumerationUtil import EnumerationUtil
        self.enumerationUtil = EnumerationUtil.getInstance()
        if "BLOCK_CELL_TYPE" not in vars(self): self.BLOCK_CELL_TYPE = None
        if "JUMP_THRU_CELL_TYPE" not in vars(self): self.JUMP_THRU_CELL_TYPE = None
        if "LADDER_CELL_TYPE" not in vars(self): self.LADDER_CELL_TYPE = None
        if "maxTileId" not in vars(self): self.maxTileId = 0
    

    @java_hints(tileTypeToTileIdsMap="ABHashtable[object, object]", maxTileId="int")
    def __init__(self, tileTypeToTileIdsMap, maxTileId):
        BasicPlatormGeographicMapCellTypeFactory._java_defaults(self)
        from ab.org.allbinary.media.graphics.geography.map.platform.BasicPlatormGeographicMapCellType import BasicPlatormGeographicMapCellType
        from ab.org.allbinary.media.graphics.geography.map.platform.BasicPlatormGeographicMapCellType import BasicPlatormGeographicMapCellType
        from ab.java.util.Enumeration import Enumeration
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellType import GeographicMapCellType
        from ab.org.allbinary.util.ABHashtable import ABHashtable
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        super(BasicPlatormGeographicMapCellTypeFactory, self).__init__()
        BasicPlatormGeographicMapCellTypeFactory._init_fields(self)
        commonStrings = CommonStrings.getInstance()
        self.logUtil.putF(commonStrings.START, self, commonStrings.INIT)
        self.maxTileId = maxTileId
        GeographicMapCellType(0, 0)
        BLOCK_CELL_TYPE = BasicPlatormGeographicMapCellType.createType(1)
        JUMP_THRU_CELL_TYPE = BLOCK_CELL_TYPE
        LADDER_CELL_TYPE = BLOCK_CELL_TYPE
        PLATFORM = "Platform"
        JUMP_TRHU = "JumpThru"
        LADDER = "Ladder"
        enumeration = tileTypeToTileIdsMap.keys()
        idsWithTypeList = None
        key = None
        basicPlatormGeographicMapCellType = None
        while self.enumerationUtil.hasMoreElements(enumeration):
            key = self.enumerationUtil.nextElement(enumeration)
            self.logUtil.putF(key, self, commonStrings.INIT)
            idsWithTypeList = tileTypeToTileIdsMap.get(key)
            basicPlatormGeographicMapCellType = BasicPlatormGeographicMapCellType(idsWithTypeList)
            if java_equals(key, PLATFORM):
                BLOCK_CELL_TYPE = basicPlatormGeographicMapCellType
            if java_equals(key, JUMP_TRHU):
                JUMP_THRU_CELL_TYPE = basicPlatormGeographicMapCellType
            if java_equals(key, LADDER):
                LADDER_CELL_TYPE = basicPlatormGeographicMapCellType
        self.BLOCK_CELL_TYPE = BLOCK_CELL_TYPE
        self.JUMP_THRU_CELL_TYPE = JUMP_THRU_CELL_TYPE
        self.LADDER_CELL_TYPE = LADDER_CELL_TYPE
        GeographicMapCellType((_jw if [_jw for _jw in (self.maxTileId - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), 0)
        GeographicMapCellType((_jw if [_jw for _jw in (self.maxTileId - 2,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), 0)
    

    def getStartType(self):
        return (_jw if [_jw for _jw in (self.maxTileId - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
    

    def getEndType(self):
        return (_jw if [_jw for _jw in (self.maxTileId - 2,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
    

    def getEmptyType(self):
        return 0
    

    @java_hints(cellType="GeographicMapCellType")
    def isPath(self, cellType):
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellType import GeographicMapCellType
        if cellType.getType() == 0:
            return True
        return False
# from java.util.Enumeration import Enumeration
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.media.graphics.geography.map.GeographicMapCellType import GeographicMapCellType
# from org.allbinary.util.ABHashtable import ABHashtable
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.EnumerationUtil import EnumerationUtil


