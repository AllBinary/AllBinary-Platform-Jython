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
# package org.allbinary.game.view

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.view.ViewPosition import ViewPosition


@java_inherited_overloads
class StaticTileLayerIntoPositionViewPosition(ViewPosition):
    tiledLayer = None
    layer = None
    

    def __init__(self):
        super(StaticTileLayerIntoPositionViewPosition, self).__init__(0, 0, 0)
    

    def getX(self):
        return java_super_call(super(StaticTileLayerIntoPositionViewPosition, self), "getX") - StaticTileLayerIntoPositionViewPosition.tiledLayer.getXP()
    

    def getY(self):
        return java_super_call(super(StaticTileLayerIntoPositionViewPosition, self), "getY") - StaticTileLayerIntoPositionViewPosition.tiledLayer.getYP()
    

    def getZ(self):
        return java_super_call(super(StaticTileLayerIntoPositionViewPosition, self), "getZ") - StaticTileLayerIntoPositionViewPosition.tiledLayer.getZP()
    

    @staticmethod
    @java_hints(tiledLayer="AllBinaryTiledLayer")
    def setTiledLayer(tiledLayer):
        from ab.org.allbinary.game.layer.AllBinaryTiledLayer import AllBinaryTiledLayer
        StaticTileLayerIntoPositionViewPosition.tiledLayer = tiledLayer
# from org.allbinary.game.layer.AllBinaryTiledLayer import AllBinaryTiledLayer
# from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
# from org.allbinary.layer.Layer import Layer
# from org.allbinary.layer.NullLayer import NullLayer


def _StaticTileLayerIntoPositionViewPosition_tiledLayer():
    from ab.org.allbinary.layer.Layer import Layer
    from ab.org.allbinary.layer.NullLayer import NullLayer
    return NullLayer.getInstance()

lazy_static(StaticTileLayerIntoPositionViewPosition, "tiledLayer", _StaticTileLayerIntoPositionViewPosition_tiledLayer)

def _StaticTileLayerIntoPositionViewPosition_layer():
    from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
    return AllBinaryLayer.NULL_ALLBINARY_LAYER

lazy_static(StaticTileLayerIntoPositionViewPosition, "layer", _StaticTileLayerIntoPositionViewPosition_layer)

