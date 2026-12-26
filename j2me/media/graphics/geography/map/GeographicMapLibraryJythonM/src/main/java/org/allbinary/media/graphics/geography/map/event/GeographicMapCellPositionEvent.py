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
# package org.allbinary.media.graphics.geography.map.event

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject


@java_inherited_overloads
class GeographicMapCellPositionEvent(AllBinaryEventObject):
    def _java_defaults(self):
        vars(self).setdefault("geographicMapCellPosition", None)

    def _init_fields(self):
        from ab.org.allbinary.graphics.CellPositionFactory import CellPositionFactory
        self.geographicMapCellPosition = CellPositionFactory.getInstance().NONE
    

    @java_hints(anyType="object", geographicMapCellPosition="CellPosition")
    def __init__(self, anyType, geographicMapCellPosition):
        GeographicMapCellPositionEvent._java_defaults(self)
        from ab.org.allbinary.graphics.CellPosition import CellPosition
        super(GeographicMapCellPositionEvent, self).__init__(anyType)
        GeographicMapCellPositionEvent._init_fields(self)
        self.geographicMapCellPosition = geographicMapCellPosition
    

    @java_hints(anyType="object")
    def init(self, anyType):
        self.setSource(anyType)
    

    @java_hints(geographicMapCellPosition="GeographicMapCellPosition")
    def setGeographicMapCellPosition(self, geographicMapCellPosition):
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        self.geographicMapCellPosition = geographicMapCellPosition
    

    def getGeographicMapCellPosition(self):
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        return self.geographicMapCellPosition
    

    def toString(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        stringBuffer = StringMaker()
        stringBuffer.append("CellPositionEvent: ")
        stringBuffer.append("\nGeographicMapCellPosition: ")
        stringBuffer.append(StringUtil.getInstance().toString(self.getGeographicMapCellPosition()))
        return unicode(stringBuffer)

    def __str__(self):
        return self.toString()
# from org.allbinary.graphics.CellPosition import CellPosition
# from org.allbinary.graphics.CellPositionFactory import CellPositionFactory
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition


