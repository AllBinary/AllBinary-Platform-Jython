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
#   
# Generated Code Do Not Modify
# package org.allbinary.game.layer.geological.resources

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPositionFactoryInterface import GeographicMapCellPositionFactoryInterface


class GeologicalGeographicMapCellPositionFactory(GeographicMapCellPositionFactoryInterface):

    def _init_fields(self):
        if "resourcePerMapCellType" not in vars(self): self.resourcePerMapCellType = None
    

    @java_hints(resourcePerMapCellType="list[int]")
    def __init__(self, resourcePerMapCellType):
        GeologicalGeographicMapCellPositionFactory._init_fields(self)
        self.resourcePerMapCellType = resourcePerMapCellType
    

    # throws Exception
    @java_hints(geographicMapInterface="BasicGeographicMap", i_column="int", i_row="int", columns="int", rows="int", width="int", height="int")
    def getInstance(self, geographicMapInterface, i_column, i_row, columns, rows, width, height):
        from ab.org.allbinary.game.layer.geological.resources.GeologicalGeographicMapCellPosition import GeologicalGeographicMapCellPosition
        from ab.org.allbinary.game.layer.geological.resources.GeologicalResource import GeologicalResource
        from ab.org.allbinary.game.layer.AllBinaryTiledLayer import AllBinaryTiledLayer
        from ab.org.allbinary.game.rand.MyRandomFactory import MyRandomFactory
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        tiledLayer = geographicMapInterface.getAllBinaryTiledLayer()
        resources = self.resourcePerMapCellType[tiledLayer.getCell(i_column, i_row)] + MyRandomFactory.getInstance().getAbsoluteNextInt(1000)
        return GeologicalGeographicMapCellPosition(i_column, i_row, columns, rows, width, height, GeologicalResource(resources))
# from org.allbinary.game.layer.AllBinaryTiledLayer import AllBinaryTiledLayer
# from org.allbinary.game.rand.MyRandomFactory import MyRandomFactory
# from org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
# from org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition


