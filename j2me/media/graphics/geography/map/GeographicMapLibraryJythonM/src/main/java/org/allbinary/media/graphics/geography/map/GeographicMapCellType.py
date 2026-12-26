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
# package org.allbinary.media.graphics.geography.map

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import lazy_static


class GeographicMapCellType(object):
    NULL_GEOGRAPHIC_MAP_CELL_TYPE_ARRAY = [None] * (0)
    NULL_GEOGRAPHIC_MAP_CELL_TYPE = None

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        if "type_" not in vars(self): self.type_ = 0
    

    @java_hints(type_="int", reset="int")
    def __init__(self, type_, reset):
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellTypeFactory import GeographicMapCellTypeFactory
        GeographicMapCellType._init_fields(self)
        self.type_ = type_
        if type_ != -2147483648:
            geographicMapCellTypeFactory = GeographicMapCellTypeFactory.getInstance()
            geographicMapCellTypeArray = geographicMapCellTypeFactory.getGeographicMapCellTypeArray()
            if geographicMapCellTypeArray[type_] is None or reset == 1:
                geographicMapCellTypeArray[type_] = self
            else:
                if reset != -1:
                    raise RuntimeError()
    

    def getType(self):
        return self.type_
    

    def toString(self):
        from ab.org.allbinary.logic.math.SmallIntegerSingletonFactory import SmallIntegerSingletonFactory
        return unicode(SmallIntegerSingletonFactory.getInstance().getAt(self.type_))

    def __str__(self):
        return self.toString()
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.math.SmallIntegerSingletonFactory import SmallIntegerSingletonFactory


def _GeographicMapCellType_NULL_GEOGRAPHIC_MAP_CELL_TYPE():
    return GeographicMapCellType(-2147483648, 0)

lazy_static(GeographicMapCellType, "NULL_GEOGRAPHIC_MAP_CELL_TYPE", _GeographicMapCellType_NULL_GEOGRAPHIC_MAP_CELL_TYPE)

