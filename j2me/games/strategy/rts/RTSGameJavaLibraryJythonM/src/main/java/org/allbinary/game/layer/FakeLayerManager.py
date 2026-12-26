# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2002 AllBinary 
#  
# By agreeing to this license you and any business entity you represent are 
# legally bound to the AllBinary Open License Version 1 legal agreement. 
#  
# You may obtain the AllBinary Open License Version 1 legal agreement from 
# AllBinary or the root directory of AllBinary's AllBinary Platform repository. 
#  
# Created By: Travis Berthelot  
# Generated Code Do Not Modify
# package org.allbinary.game.layer

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.media.graphics.geography.map.GeographicMapCompositeInterface import GeographicMapCompositeInterface
from ab.org.allbinary.game.layer.AllBinaryGameLayerManager import AllBinaryGameLayerManager


@java_inherited_overloads
class FakeLayerManager(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(AllBinaryGameLayerManager, GeographicMapCompositeInterface))
    def _java_defaults(self):
        vars(self).setdefault("geographicMapInterfaceArray", None)
        vars(self).setdefault("cachedGeographicMapCellTypes", None)

    def _init_fields(self):
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellType import GeographicMapCellType
        self.geographicMapInterfaceArray = BasicGeographicMap.NULL_BASIC_GEOGRAPHIC_MAP_ARRAY
        self.cachedGeographicMapCellTypes = GeographicMapCellType.NULL_GEOGRAPHIC_MAP_CELL_TYPE_ARRAY
    

    @java_hints(gameInfo="GameInfo")
    def __init__(self, gameInfo):
        FakeLayerManager._java_defaults(self)
        from ab.org.allbinary.game.GameInfo import GameInfo
        from ab.org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
        super(FakeLayerManager, self).__init__(BasicColorFactory.getInstance().BLACK, BasicColorFactory.getInstance().WHITE, gameInfo)
        FakeLayerManager._init_fields(self)
    

    def getGeographicMapInterface(self):
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
        return self.geographicMapInterfaceArray
    

    @java_hints(geographicMapInterfaceArray="list[BasicGeographicMap]")
    def setGeographicMapInterface(self, geographicMapInterfaceArray):
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellType import GeographicMapCellType
        self.geographicMapInterfaceArray = geographicMapInterfaceArray
        self.cachedGeographicMapCellTypes = [None] * (len(self.geographicMapInterfaceArray))
    

    def geographicMapCellTypeArray(self):
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellType import GeographicMapCellType
        return self.cachedGeographicMapCellTypes
# from org.allbinary.game.GameInfo import GameInfo
# from org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
# from org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
# from org.allbinary.media.graphics.geography.map.GeographicMapCellType import GeographicMapCellType


