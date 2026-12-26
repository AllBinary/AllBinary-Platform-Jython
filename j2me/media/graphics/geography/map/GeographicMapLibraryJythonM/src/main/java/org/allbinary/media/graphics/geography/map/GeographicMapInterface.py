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


# Java interface
class GeographicMapInterface(object):
    

    def getId(self):
        raise NotImplementedError()
    

    def getName(self):
        raise NotImplementedError()
    

    def reset(self):
        raise NotImplementedError()
    

    def getAllBinaryTiledLayer(self):
        from ab.org.allbinary.game.layer.AllBinaryTiledLayer import AllBinaryTiledLayer
        raise NotImplementedError()
    

    # throws Exception
    @java_hints(layer="Layer", currentCellPositionArray="list[list[GeographicMapCellPosition]]", cellPositionArray="list[list[GeographicMapCellPosition]]")
    def getCellPositionsAt(self, layer, currentCellPositionArray, cellPositionArray):
        from ab.org.allbinary.layer.Layer import Layer
        raise NotImplementedError()
    

    # throws Exception
    @java_hints(x="int", y="int")
    def getCellPositionAtXY(self, x, y):
        raise NotImplementedError()
    

    # throws Exception
    @java_hints(x="int", y="int")
    def getCellPositionAtXYNoThrow(self, x, y):
        raise NotImplementedError()
    

    @java_hints(cellTypeId="int")
    def getCellTypeFromMapCellTypeInt(self, cellTypeId):
        raise NotImplementedError()
    

    # throws Exception
    @java_hints(x="int", y="int")
    def getCellTypeAtXY(self, x, y):
        raise NotImplementedError()
    

    # throws Exception
    @java_hints(geographicMapCellPosition="GeographicMapCellPosition")
    def getCellTypeAt(self, geographicMapCellPosition):
        raise NotImplementedError()
    

    def getGeographicMapCellPositionFactory(self):
        raise NotImplementedError()
    

    def getGeographicMapCellPositionFactoryInterface(self):
        raise NotImplementedError()
    

    def getForegroundBasicColor(self):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        raise NotImplementedError()
    

    def getBackgroundBasicColor(self):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        raise NotImplementedError()
# from org.allbinary.game.layer.AllBinaryTiledLayer import AllBinaryTiledLayer
# from org.allbinary.graphics.color.BasicColor import BasicColor
# from org.allbinary.layer.Layer import Layer


