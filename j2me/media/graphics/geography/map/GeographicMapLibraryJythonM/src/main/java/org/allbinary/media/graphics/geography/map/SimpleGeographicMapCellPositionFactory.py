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
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPositionFactoryInterface import GeographicMapCellPositionFactoryInterface


class SimpleGeographicMapCellPositionFactory(GeographicMapCellPositionFactoryInterface):
    NULL_GEOGRAPHIC_MAP_CELL_POSITION = None
    

    @java_hints(geographicMapInterface="BasicGeographicMap", i_column="int", i_row="int", columns="int", rows="int", width="int", height="int")
    def getInstance(self, geographicMapInterface, i_column, i_row, columns, rows, width, height):
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        return GeographicMapCellPosition(i_column, i_row, columns, rows, width, height)


def _SimpleGeographicMapCellPositionFactory_NULL_GEOGRAPHIC_MAP_CELL_POSITION():
    from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
    return GeographicMapCellPosition(-1, -1, -1, -1, -1, -1)

lazy_static(SimpleGeographicMapCellPositionFactory, "NULL_GEOGRAPHIC_MAP_CELL_POSITION", _SimpleGeographicMapCellPositionFactory_NULL_GEOGRAPHIC_MAP_CELL_POSITION)

