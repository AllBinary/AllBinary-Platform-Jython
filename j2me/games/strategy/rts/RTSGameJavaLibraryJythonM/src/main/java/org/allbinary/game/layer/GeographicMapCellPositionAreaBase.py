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
# package org.allbinary.game.layer

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.game.layer.GeographicMapCellPositionAreaInterface import GeographicMapCellPositionAreaInterface


class GeographicMapCellPositionAreaBase(GeographicMapCellPositionAreaInterface):
    NULL_GEOGRPAHIC_MAP_POSITION_AREA_BASE = None
    

    def getNextSurroundingGeographicMapCellPosition(self):
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        raise RuntimeError()
    

    def getOccupyingGeographicMapCellPositionList(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        raise RuntimeError()
    

    def getSurroundingGeographicMapCellPositionList(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        raise RuntimeError()
    

    # throws Exception
    @java_hints(geographicMapInterface="BasicGeographicMap")
    def update(self, geographicMapInterface):
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
        raise RuntimeError()
# from org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
# from org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
# from org.allbinary.util.BasicArrayList import BasicArrayList


def _GeographicMapCellPositionAreaBase_NULL_GEOGRPAHIC_MAP_POSITION_AREA_BASE():
    return GeographicMapCellPositionAreaBase()

lazy_static(GeographicMapCellPositionAreaBase, "NULL_GEOGRPAHIC_MAP_POSITION_AREA_BASE", _GeographicMapCellPositionAreaBase_NULL_GEOGRPAHIC_MAP_POSITION_AREA_BASE)

