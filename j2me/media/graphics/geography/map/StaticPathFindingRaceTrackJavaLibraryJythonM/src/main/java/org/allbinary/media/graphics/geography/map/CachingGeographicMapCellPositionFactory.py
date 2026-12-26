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

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMapCellPositionFactory import BasicGeographicMapCellPositionFactory


@java_inherited_overloads
class CachingGeographicMapCellPositionFactory(BasicGeographicMapCellPositionFactory):
    

    @java_hints(geographicMapInterface="BasicGeographicMap")
    def __init__(self, geographicMapInterface):
        super(CachingGeographicMapCellPositionFactory, self).__init__(geographicMapInterface)
    

    # throws Exception
    @java_hints(i_column="int", i_row="int", width="int", height="int")
    def createInstance(self, i_column, i_row, width, height):
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPositionFactory import GeographicMapCellPositionFactory
        from ab.org.allbinary.graphics.CellPosition import CellPosition
        from ab.org.allbinary.util.ABHashtable import ABHashtable
        hashtable = GeographicMapCellPositionFactory.getHashtable()
        cellPositionKey = CellPosition.toStringColRow(i_column, i_row)
        cellPositionCanBeNull = hashtable.get(cellPositionKey)
        if cellPositionCanBeNull is None:
            cellPositionCanBeNull = self.geographicMapCellPositionFactoryInterface.getInstance(self.geographicMapInterface, i_column, i_row, self.getColumns(), self.getRows(), width, height)
            self.geographicMapCellPositionArray[i_row][i_column] = cellPositionCanBeNull
            hashtable.put(cellPositionKey, cellPositionCanBeNull)
        return cellPositionCanBeNull
# from org.allbinary.graphics.CellPosition import CellPosition
# from org.allbinary.util.ABHashtable import ABHashtable


