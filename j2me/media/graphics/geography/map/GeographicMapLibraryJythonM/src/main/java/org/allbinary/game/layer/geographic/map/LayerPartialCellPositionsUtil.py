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
# package org.allbinary.game.layer.geographic.map

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class LayerPartialCellPositionsUtil(object):
    instance = None
    

    # throws Exception
    @java_hints(geographicMapInterface="BasicGeographicMap", layerInterface="AllBinaryLayer", reusableList="BasicArrayList")
    def getAll(self, geographicMapInterface, layerInterface, reusableList):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        from ab.org.allbinary.media.graphics.geography.map.SimpleGeographicMapCellPositionFactory import SimpleGeographicMapCellPositionFactory
        reusableList.clear()
        topLeftGeographicMapCellPosition = geographicMapInterface.getCellPositionAtXYNoThrow(layerInterface.getXP(), layerInterface.getYP())
        topRightGeographicMapCellPosition = geographicMapInterface.getCellPositionAtXYNoThrow(layerInterface.getXP() + layerInterface.getWidth(), layerInterface.getYP())
        bottomLeftGeographicMapCellPosition = geographicMapInterface.getCellPositionAtXYNoThrow(layerInterface.getXP(), layerInterface.getYP() + layerInterface.getHeight())
        bottomRightGeographicMapCellPosition = geographicMapInterface.getCellPositionAtXYNoThrow(layerInterface.getXP() + layerInterface.getWidth(), layerInterface.getYP() + layerInterface.getHeight())
        if topLeftGeographicMapCellPosition is not SimpleGeographicMapCellPositionFactory.NULL_GEOGRAPHIC_MAP_CELL_POSITION:
            reusableList.add(topLeftGeographicMapCellPosition)
        if topRightGeographicMapCellPosition is not SimpleGeographicMapCellPositionFactory.NULL_GEOGRAPHIC_MAP_CELL_POSITION and topLeftGeographicMapCellPosition is not topRightGeographicMapCellPosition:
            reusableList.add(topRightGeographicMapCellPosition)
        if bottomLeftGeographicMapCellPosition is not SimpleGeographicMapCellPositionFactory.NULL_GEOGRAPHIC_MAP_CELL_POSITION and not (reusableList.contains(bottomLeftGeographicMapCellPosition)):
            reusableList.add(bottomLeftGeographicMapCellPosition)
        if bottomRightGeographicMapCellPosition is not SimpleGeographicMapCellPositionFactory.NULL_GEOGRAPHIC_MAP_CELL_POSITION and not (reusableList.contains(bottomRightGeographicMapCellPosition)):
            reusableList.add(bottomRightGeographicMapCellPosition)
        return reusableList
    

    # throws Exception
    @java_hints(geographicMapInterface="BasicGeographicMap", layerInterface="AllBinaryLayer", dx="int", dy="int", reusableList="BasicArrayList")
    def getAllDXY(self, geographicMapInterface, layerInterface, dx, dy, reusableList):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        from ab.org.allbinary.media.graphics.geography.map.SimpleGeographicMapCellPositionFactory import SimpleGeographicMapCellPositionFactory
        reusableList.clear()
        topLeftGeographicMapCellPosition = geographicMapInterface.getCellPositionAtXYNoThrow(layerInterface.getXP() + dx, layerInterface.getYP() + dy)
        topRightGeographicMapCellPosition = geographicMapInterface.getCellPositionAtXYNoThrow(layerInterface.getXP() + layerInterface.getWidth() + dx, layerInterface.getYP() + dy)
        bottomLeftGeographicMapCellPosition = geographicMapInterface.getCellPositionAtXYNoThrow(layerInterface.getXP() + dx, layerInterface.getYP() + layerInterface.getHeight() + dy)
        bottomRightGeographicMapCellPosition = geographicMapInterface.getCellPositionAtXYNoThrow(layerInterface.getXP() + layerInterface.getWidth() + dx, layerInterface.getYP() + layerInterface.getHeight() + dy)
        if topLeftGeographicMapCellPosition is not SimpleGeographicMapCellPositionFactory.NULL_GEOGRAPHIC_MAP_CELL_POSITION:
            reusableList.add(topLeftGeographicMapCellPosition)
        if topRightGeographicMapCellPosition is not SimpleGeographicMapCellPositionFactory.NULL_GEOGRAPHIC_MAP_CELL_POSITION and topLeftGeographicMapCellPosition is not topRightGeographicMapCellPosition:
            reusableList.add(topRightGeographicMapCellPosition)
        if bottomLeftGeographicMapCellPosition is not SimpleGeographicMapCellPositionFactory.NULL_GEOGRAPHIC_MAP_CELL_POSITION and not (reusableList.contains(bottomLeftGeographicMapCellPosition)):
            reusableList.add(bottomLeftGeographicMapCellPosition)
        if bottomRightGeographicMapCellPosition is not SimpleGeographicMapCellPositionFactory.NULL_GEOGRAPHIC_MAP_CELL_POSITION and not (reusableList.contains(bottomRightGeographicMapCellPosition)):
            reusableList.add(bottomRightGeographicMapCellPosition)
        return reusableList
    

    @staticmethod
    def getInstance():
        return LayerPartialCellPositionsUtil.instance
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
# from org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
# from org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
# from org.allbinary.media.graphics.geography.map.SimpleGeographicMapCellPositionFactory import SimpleGeographicMapCellPositionFactory


def _LayerPartialCellPositionsUtil_instance():
    return LayerPartialCellPositionsUtil()

lazy_static(LayerPartialCellPositionsUtil, "instance", _LayerPartialCellPositionsUtil_instance)

