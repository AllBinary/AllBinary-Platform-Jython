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
# package org.allbinary.game.behavior.topview

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


# Java interface
class TopViewCharacterInterface(object):
    

    @java_hints(geographicMapInterfaceArray="list[BasicGeographicMap]", geographicMapCellTypeArray="list[GeographicMapCellType]", x="int", y="int")
    def terrainMove(self, geographicMapInterfaceArray, geographicMapCellTypeArray, x, y):
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellType import GeographicMapCellType
        raise NotImplementedError()
    

    # throws Exception
    @java_hints(x="int", y="int", geographicMapInterfaceArray="list[BasicGeographicMap]", geographicMapCellTypeArray="list[GeographicMapCellType]", geographicMapCellPosition="GeographicMapCellPosition")
    def terrainEvent(self, x, y, geographicMapInterfaceArray, geographicMapCellTypeArray, geographicMapCellPosition):
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellType import GeographicMapCellType
        raise NotImplementedError()
    

    def move(self):
        raise NotImplementedError()
    

    def upp(self):
        raise NotImplementedError()
    

    def leftp(self):
        raise NotImplementedError()
    

    def rightp(self):
        raise NotImplementedError()
    

    # throws Exception
    def reset(self):
        raise NotImplementedError()
# from org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
# from org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
# from org.allbinary.media.graphics.geography.map.GeographicMapCellType import GeographicMapCellType


