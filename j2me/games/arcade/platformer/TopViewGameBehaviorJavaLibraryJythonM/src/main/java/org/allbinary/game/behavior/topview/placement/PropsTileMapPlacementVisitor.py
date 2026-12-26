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
from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.game.behavior.topview.placement.TileMapPlacementVisitor import TileMapPlacementVisitor


@java_inherited_overloads
class PropsTileMapPlacementVisitor(TileMapPlacementVisitor):
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("randomFactory", None)

    def _init_fields(self):
        from ab.org.allbinary.game.rand.MyRandomFactory import MyRandomFactory
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        self.randomFactory = MyRandomFactory.getInstance()

    def __init__(self):
        PropsTileMapPlacementVisitor._java_defaults(self)
        super(PropsTileMapPlacementVisitor, self).__init__()
        PropsTileMapPlacementVisitor._init_fields(self)
    

    @java_hints(lastMap="TiledMap", mapData="list[list[int]]")
    def visit(self, lastMap, mapData):
        from ab.org.mapeditor.core.TileLayer import TileLayer
        from ab.org.mapeditor.core.TiledMap import TiledMap
        layerIndex = 0
        tileLayer = (lastMap.getLayer(layerIndex))
        mapArray = tileLayer.getMapArray()
        size = len(mapData)
        size2 = len(mapData[0])
        for index in range(0, size):
            for index2 in range(0, size2):
                if mapArray[index][index2] == 14:
                    pass
                else:
                    self.visit2(mapArray, mapData, index, index2)
                if (index % 7 if index >= 0 else -(-index % 7)) == 0:
                    if mapArray[index][index2] == 19:
                        randomInt = self.randomFactory.getAbsoluteNextIntAllowZero(3)
                        if randomInt == 0:
                            mapData[index][index2] = 1
                        elif randomInt == 1:
                            mapData[index][index2] = 81
                        elif randomInt == 2:
                            mapData[index][index2] = 97
                    elif mapArray[index][index2] == 17:
                        randomInt = self.randomFactory.getAbsoluteNextIntAllowZero(3)
                        if randomInt == 0:
                            mapData[index][index2] = 17
                        elif randomInt == 1:
                            mapData[index][index2] = 81
                        elif randomInt == 2:
                            mapData[index][index2] = 97
                if (index2 % 7 if index2 >= 0 else -(-index2 % 7)) == 0:
                    if mapArray[index][index2] == 34:
                        randomInt = self.randomFactory.getAbsoluteNextIntAllowZero(4)
                        if randomInt == 0:
                            mapData[index][index2] = 33
                        elif randomInt == 1:
                            mapData[index][index2] = 65
                        elif randomInt == 2:
                            mapData[index][index2] = 81
                        elif randomInt == 3:
                            mapData[index][index2] = 97
    

    @java_hints(mapArray="list[list[int]]", mapData="list[list[int]]", index="int", index2="int")
    def visit2(self, mapArray, mapData, index, index2):
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        commonStrings = CommonStrings.getInstance()
        countX = 0
        countY = 0
        index3 = (_jw if [_jw for _jw in (index - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
        for index4 in range((_jw if [_jw for _jw in (index2 - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), 0, -1):
            index3 = index3 - 1 if index3 != -2147483648 else 2147483647
            if index3 < 0 or index4 < 0:
                return
            if mapArray[index3][index4] != 14 or mapData[index3][index4] != 0:
                if countX > 10 and countY > 10:
                    for index5 in range((_jw if [_jw for _jw in (index3 + 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), (_jw if [_jw for _jw in (index - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)):
                        for index6 in range((_jw if [_jw for _jw in (index4 + 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), (_jw if [_jw for _jw in (index2 - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)):
                            if mapArray[index5][index6] != 14 or mapData[index5][index6] != 0:
                                return
                    x = (_jw if [_jw for _jw in (index - (java_idiv(countX, 2)),)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
                    y = (_jw if [_jw for _jw in (index2 - (java_idiv(countY, 2)),)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
                    if x >= 0 and y >= 0 and x < len(mapData) and y < len(mapData[0]):
                        pass
                return
            countY = countY + 1 if countY != 2147483647 else -2147483648
            countX = countX + 1 if countX != 2147483647 else -2147483648
# from org.allbinary.game.rand.MyRandomFactory import MyRandomFactory
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.mapeditor.core.TileLayer import TileLayer
# from org.mapeditor.core.TiledMap import TiledMap


