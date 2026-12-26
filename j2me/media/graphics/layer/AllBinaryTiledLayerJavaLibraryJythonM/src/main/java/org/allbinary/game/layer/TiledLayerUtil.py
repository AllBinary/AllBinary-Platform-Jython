# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2006 AllBinary 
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


class TiledLayerUtil(object):
    instance = None
    

    @staticmethod
    def getInstance():
        return TiledLayerUtil.instance
    

    @java_hints(terrainTiledLayer="AllBinaryTiledLayer", x="int", width="int", mapBorderBufferWidth="int")
    def keepOnBorderdMapX(self, terrainTiledLayer, x, width, mapBorderBufferWidth):
        newX = x
        maxRight = terrainTiledLayer.getWidth() - width - mapBorderBufferWidth
        if (_jw if [_jw for _jw in (x + width,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000) > maxRight:
            newX = maxRight
        if x < mapBorderBufferWidth:
            newX = mapBorderBufferWidth
        return newX
    

    @java_hints(terrainTiledLayer="AllBinaryTiledLayer", y="int", height="int", mapBorderBufferHeight="int")
    def keepOnBorderdMapY(self, terrainTiledLayer, y, height, mapBorderBufferHeight):
        newY = y
        maxBottom = terrainTiledLayer.getHeight() - height - mapBorderBufferHeight
        if (_jw if [_jw for _jw in (y + height,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000) > maxBottom:
            newY = maxBottom
        if y < mapBorderBufferHeight:
            newY = mapBorderBufferHeight
        return newY
    

    @java_hints(terrainTiledLayer="AllBinaryTiledLayer", x="int", width="int")
    def keepOnMapX(self, terrainTiledLayer, x, width):
        newX = x
        maxRight = terrainTiledLayer.getWidth() - width
        if x >= maxRight:
            newX = maxRight
        if x < 0:
            newX = 0
        return newX
    

    @java_hints(terrainTiledLayer="AllBinaryTiledLayer", y="int", height="int")
    def keepOnMapY(self, terrainTiledLayer, y, height):
        newY = y
        maxBottom = terrainTiledLayer.getHeight() - height
        if y >= maxBottom:
            newY = maxBottom
        if y < 0:
            newY = 0
        return newY


def _TiledLayerUtil_instance():
    return TiledLayerUtil()

lazy_static(TiledLayerUtil, "instance", _TiledLayerUtil_instance)

