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
# package org.allbinary.graphics

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.org.allbinary.graph.V import V


@java_inherited_overloads
class CellPosition(V):
    def _java_defaults(self):
        vars(self).setdefault("id", 0)
        vars(self).setdefault("column", 0)
        vars(self).setdefault("row", 0)

    def _init_fields(self):
        if "id" not in vars(self): self.id = 0
        if "column" not in vars(self): self.column = 0
        if "row" not in vars(self): self.row = 0
    

    @java_hints(column="int", row="int", columns="int", rows="int")
    def __init__(self, column, row, columns, rows):
        CellPosition._java_defaults(self)
        super(CellPosition, self).__init__()
        CellPosition._init_fields(self)
        self.column = column
        self.row = row
        self.id = (_jw if [_jw for _jw in ((row * columns) + column,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
    

    def getColumn(self):
        return self.column
    

    def getRow(self):
        return self.row
    

    def toString(self):
        return CellPosition.toStringColRow(self.getColumn(), self.getRow())

    def __str__(self):
        return self.toString()
    

    @staticmethod
    @java_hints(basicGeographicMapCellPosition="CellPosition")
    def toStringCellPosition(basicGeographicMapCellPosition):
        return CellPosition.toStringColRow(basicGeographicMapCellPosition.getColumn(), basicGeographicMapCellPosition.getRow())
    

    @staticmethod
    @java_hints(i_column="int", i_row="int")
    def toStringColRow(i_column, i_row):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        stringBuffer = StringMaker()
        commonSeps = CommonSeps.getInstance()
        stringBuffer.append(commonSeps.PARENTHESIS_OPEN)
        stringBuffer.appendint(i_column)
        stringBuffer.append(commonSeps.COMMA)
        stringBuffer.appendint(i_row)
        stringBuffer.append(commonSeps.PARENTHESIS_CLOSE)
        return unicode(stringBuffer)
    

    def getId(self):
        return self.id
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.string.CommonSeps import CommonSeps


