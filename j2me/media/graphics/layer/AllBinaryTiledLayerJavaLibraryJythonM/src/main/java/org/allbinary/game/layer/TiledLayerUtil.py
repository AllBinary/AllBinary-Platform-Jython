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

from ab.java.lang.JavaRuntimeStatic import lazy_static


class TiledLayerUtil(object):
    instance = None
    

    @staticmethod
    def getInstance():
        return TiledLayerUtil.instance
    

    def keepOnBorderdMapX(self, terrainTiledLayer, x, width, mapBorderBufferWidth):
        newX = x
        maxRight = terrainTiledLayer.getWidth() - width - mapBorderBufferWidth
        if x + width > maxRight:
            newX = maxRight
        if x < mapBorderBufferWidth:
            newX = mapBorderBufferWidth
        return newX
    

    def keepOnBorderdMapY(self, terrainTiledLayer, y, height, mapBorderBufferHeight):
        newY = y
        maxBottom = terrainTiledLayer.getHeight() - height - mapBorderBufferHeight
        if y + height > maxBottom:
            newY = maxBottom
        if y < mapBorderBufferHeight:
            newY = mapBorderBufferHeight
        return newY
    

    def keepOnMapX(self, terrainTiledLayer, x, width):
        newX = x
        maxRight = terrainTiledLayer.getWidth() - width
        if x >= maxRight:
            newX = maxRight
        if x < 0:
            newX = 0
        return newX
    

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

