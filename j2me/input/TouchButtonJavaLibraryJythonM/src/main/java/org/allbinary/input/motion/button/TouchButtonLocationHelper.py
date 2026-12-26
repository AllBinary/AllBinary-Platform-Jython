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
# package org.allbinary.input.motion.button

from __future__ import absolute_import, division, print_function, unicode_literals

import math
from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string


class TouchButtonLocationHelper(object):

    def _init_fields(self):
        if "totalColumns" not in vars(self): self.totalColumns = 0
        if "totalRows" not in vars(self): self.totalRows = 0
        if "columnsRemainder" not in vars(self): self.columnsRemainder = 0
        if "rowsRemainder" not in vars(self): self.rowsRemainder = 0
        if "columnsRemainderHalf" not in vars(self): self.columnsRemainderHalf = 0
        if "rowsRemainderHalf" not in vars(self): self.rowsRemainderHalf = 0
    

    def __init__(self):
        from ab.org.allbinary.input.motion.button.CommonButtons import CommonButtons
        from ab.org.allbinary.graphics.displayable.DisplayInfoSingleton import DisplayInfoSingleton
        TouchButtonLocationHelper._init_fields(self)
        buttonSize = CommonButtons.getInstance().STANDARD_BUTTON_SIZE
        displayInfo = DisplayInfoSingleton.getInstance()
        self.totalColumns = java_round((float(displayInfo.getLastWidth()) / float(buttonSize) if float(buttonSize) else java_fdiv(float(displayInfo.getLastWidth()), float(buttonSize))), 32)
        self.totalRows = java_round((float(displayInfo.getLastHeight()) / float(buttonSize) if float(buttonSize) else java_fdiv(float(displayInfo.getLastHeight()), float(buttonSize))), 32)
        self.columnsRemainder = displayInfo.getLastWidth() % buttonSize
        self.columnsRemainderHalf = (int(self.columnsRemainder) >> (int(1) & 31))
        self.rowsRemainder = displayInfo.getLastHeight() % buttonSize
        self.rowsRemainderHalf = (int(self.rowsRemainder) >> (int(1) & 31))
    

    def getTotalColumns(self):
        return self.totalColumns
    

    def getTotalRows(self):
        return self.totalRows
    

    def getColumnsRemainder(self):
        return self.columnsRemainder
    

    def getRowsRemainder(self):
        return self.rowsRemainder
    

    def getColumnsRemainderHalf(self):
        return self.columnsRemainderHalf
    

    def getRowsRemainderHalf(self):
        return self.rowsRemainderHalf
    

    def toString(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        stringBuffer = StringMaker()
        stringBuffer.append("totalColumns: ")
        stringBuffer.appendint(self.totalColumns)
        stringBuffer.append(" totalRows: ")
        stringBuffer.appendint(self.totalRows)
        stringBuffer.append(" columnsRemainder: ")
        stringBuffer.appendint(self.columnsRemainder)
        stringBuffer.append(" rowsRemainder: ")
        stringBuffer.appendint(self.rowsRemainder)
        stringBuffer.append(" columnsRemainderHalf: ")
        stringBuffer.appendint(self.columnsRemainderHalf)
        stringBuffer.append(" rowsRemainderHalf: ")
        stringBuffer.appendint(self.rowsRemainderHalf)
        return unicode(stringBuffer)

    def __str__(self):
        return self.toString()
# from org.allbinary.graphics.displayable.DisplayInfoSingleton import DisplayInfoSingleton
# from org.allbinary.logic.string.StringMaker import StringMaker


