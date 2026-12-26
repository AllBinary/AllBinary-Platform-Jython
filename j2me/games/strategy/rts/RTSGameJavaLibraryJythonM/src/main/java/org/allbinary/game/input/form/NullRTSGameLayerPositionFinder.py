# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2003 AllBinary 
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
# package org.allbinary.game.input.form

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.game.input.LayerPositionFinderInterface import LayerPositionFinderInterface


class NullRTSGameLayerPositionFinder(LayerPositionFinderInterface):
    instance = None
    

    @staticmethod
    def getInstance():
        return NullRTSGameLayerPositionFinder.instance
    

    def __init__(self):
        pass
    

    @java_hints(geographicMapCellPosition="GeographicMapCellPosition")
    def getLayerInterface(self, geographicMapCellPosition):
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        from ab.org.allbinary.media.graphics.geography.map.drop.DropCellPositionHistory import DropCellPositionHistory
        layerInterface = DropCellPositionHistory.getInstance().getLayerInterface(geographicMapCellPosition)
        return layerInterface
# from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
# from org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
# from org.allbinary.media.graphics.geography.map.drop.DropCellPositionHistory import DropCellPositionHistory


def _NullRTSGameLayerPositionFinder_instance():
    return NullRTSGameLayerPositionFinder()

lazy_static(NullRTSGameLayerPositionFinder, "instance", _NullRTSGameLayerPositionFinder_instance)

