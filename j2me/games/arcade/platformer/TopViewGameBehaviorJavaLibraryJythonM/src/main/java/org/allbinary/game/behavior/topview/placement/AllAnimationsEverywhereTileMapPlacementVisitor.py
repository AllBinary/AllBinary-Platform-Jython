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
# package org.allbinary.game.behavior.topview.placement

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.game.behavior.topview.placement.TileMapPlacementVisitor import TileMapPlacementVisitor


@java_inherited_overloads
class AllAnimationsEverywhereTileMapPlacementVisitor(TileMapPlacementVisitor):

    def __init__(self):
        super(AllAnimationsEverywhereTileMapPlacementVisitor, self).__init__()
    

    @java_hints(lastMap="TiledMap", mapData="list[list[int]]")
    def visit(self, lastMap, mapData):
        from ab.org.mapeditor.core.TiledMap import TiledMap
        size = len(mapData)
        size2 = (_jw if [_jw for _jw in (len(mapData[0]) - 7,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
        for index in range(0, size):
            for index2 in range(0, size2, 7):
                mapData[index][index2] = 1
                mapData[index][index2 + 1] = 17
                mapData[index][index2 + 2] = 33
                mapData[index][index2 + 3] = 49
                mapData[index][index2 + 4] = 65
                mapData[index][index2 + 5] = 81
                mapData[index][index2 + 6] = 97
# from org.mapeditor.core.TiledMap import TiledMap


