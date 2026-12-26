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
from ab.org.allbinary.view.ViewPosition import ViewPosition


@java_inherited_overloads
class TileLayerPositionIntoViewPosition(ViewPosition):
    def _java_defaults(self):
        vars(self).setdefault("tiledLayer", None)

    def _init_fields(self):
        from ab.org.allbinary.layer.NullLayer import NullLayer
        self.tiledLayer = NullLayer.getInstance()
    

    def __init__(self):
        TileLayerPositionIntoViewPosition._java_defaults(self)
        super(TileLayerPositionIntoViewPosition, self).__init__(0, 0, 0)
        TileLayerPositionIntoViewPosition._init_fields(self)
    

    def getX(self):
        return java_super_call(super(TileLayerPositionIntoViewPosition, self), "getX") - self.tiledLayer.getXP()
    

    def getY(self):
        return java_super_call(super(TileLayerPositionIntoViewPosition, self), "getY") - self.tiledLayer.getYP()
    

    def getZ(self):
        return java_super_call(super(TileLayerPositionIntoViewPosition, self), "getZ") - self.tiledLayer.getZP()
    

    @java_hints(tiledLayer="AllBinaryTiledLayer")
    def setTiledLayer(self, tiledLayer):
        from ab.org.allbinary.game.layer.AllBinaryTiledLayer import AllBinaryTiledLayer
        self.tiledLayer = tiledLayer
# from org.allbinary.game.layer.AllBinaryTiledLayer import AllBinaryTiledLayer
# from org.allbinary.layer.Layer import Layer
# from org.allbinary.layer.NullLayer import NullLayer


